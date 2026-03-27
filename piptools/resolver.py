from __future__ import annotations
import collections
import copy
import typing as _t
from abc import ABCMeta, abstractmethod
from collections.abc import Container, Iterable, Iterator
from functools import partial
from itertools import chain, count, groupby
import click
from pip._internal.exceptions import DistributionNotFound
from pip._internal.operations.build.build_tracker import get_build_tracker, update_env_context_manager
from pip._internal.req import InstallRequirement
from pip._internal.resolution.resolvelib.base import Candidate
from pip._internal.resolution.resolvelib.candidates import ExtrasCandidate
from pip._internal.resolution.resolvelib.resolver import Resolver
from pip._internal.utils.logging import indent_log
from pip._internal.utils.temp_dir import TempDirectory, global_tempdir_manager
from pip._vendor.packaging.specifiers import SpecifierSet
from pip._vendor.resolvelib.resolvers import ResolutionImpossible, Result
from piptools.cache import DependencyCache
from piptools.repositories.base import BaseRepository
from ._compat import canonicalize_name, create_wheel_cache
from ._internal import _pip_api
from .exceptions import PipToolsError
from .logging import log
from .utils import UNSAFE_PACKAGES, as_tuple, format_requirement, format_specifier, is_pinned_requirement, is_url_requirement, key_from_ireq, key_from_req, omit_list_value, strip_extras
green = partial(click.style, fg='green')
magenta = partial(click.style, fg='magenta')

class RequirementSummary:
    """
    Summary of a requirement's properties for comparison purposes.
    """

    def __init__(self, ireq: InstallRequirement) -> None:
        self.req = ireq.req
        self.key = key_from_ireq(ireq)
        self.extras = frozenset(ireq.extras)
        self.specifier = ireq.specifier

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, self.__class__):
            return NotImplemented
        return self.key == other.key and self.specifier == other.specifier and (self.extras == other.extras)

    def __hash__(self) -> int:
        return hash((self.key, self.specifier, self.extras))

    def __str__(self) -> str:
        return repr((self.key, str(self.specifier), sorted(self.extras)))

def combine_install_requirements(ireqs: Iterable[InstallRequirement]) -> InstallRequirement:
    """
    Return a single install requirement that reflects a combination of
    all the inputs.
    """
    pass

class BaseResolver(metaclass=ABCMeta):
    repository: BaseRepository
    unsafe_constraints: set[InstallRequirement]

    @abstractmethod
    def resolve(self, max_rounds: int) -> set[InstallRequirement]:
        """
        Find concrete package versions for all the given InstallRequirements
        and their recursive dependencies.
        :returns: a set of pinned ``InstallRequirement``\\ s.
        """
        pass

    def resolve_hashes(self, ireqs: set[InstallRequirement]) -> dict[InstallRequirement, set[str]]:
        """
        Find acceptable hashes for all of the given ``InstallRequirement``\\ s.
        """
        pass

    def _filter_out_unsafe_constraints(self, ireqs: set[InstallRequirement], unsafe_packages: Container[str]) -> None:
        """
        Remove from a given set of ``InstallRequirement``\\ s unsafe constraints.
        """
        pass

class LegacyResolver(BaseResolver):
    """
    Wrapper for the (deprecated) legacy dependency resolver.
    """

    def __init__(self, constraints: Iterable[InstallRequirement], existing_constraints: dict[str, InstallRequirement], repository: BaseRepository, cache: DependencyCache, prereleases: bool | None=False, clear_caches: bool=False, allow_unsafe: bool=False, unsafe_packages: set[str] | None=None) -> None:
        """Initialize LegacyResolver.

        :param constraints: the constraints given
        :type constraints: Iterable[InstallRequirement]
        :param existing_constraints: constraints already present
        :param repository: the repository to get the constraints from
        :type repository: BaseRepository
        :param cache: the cache to be used
        :param prereleases: whether prereleases should be taken into account when resolving
            (default is :py:data:`False`)
        :param clear_caches: whether to clear repository and dependency caches before resolving
            (default is :py:data:`False`)
        :param allow_unsafe: whether unsafe packages should be allowed in the resulting requirements
            (default is :py:data:`False`)
        :param unsafe_packages: packages to be considered as unsafe
            (default is :py:data:`None`)
        :type unsafe_packages: set[str]
        :raises: ``PipToolsError`` if the legacy resolver is not enabled
        """
        self.our_constraints = set(constraints)
        self.their_constraints: set[InstallRequirement] = set()
        self.repository = repository
        self.dependency_cache = cache
        self.prereleases = prereleases
        self.clear_caches = clear_caches
        self.allow_unsafe = allow_unsafe
        self.unsafe_constraints: set[InstallRequirement] = set()
        self.unsafe_packages = unsafe_packages or UNSAFE_PACKAGES
        options = self.repository.options
        if 'legacy-resolver' not in options.deprecated_features_enabled:
            raise PipToolsError('Legacy resolver deprecated feature must be enabled.')
        options.features_enabled = omit_list_value(options.features_enabled, '2020-resolver')

    @property
    def constraints(self) -> set[InstallRequirement]:
        pass

    def resolve(self, max_rounds: int=10) -> set[InstallRequirement]:
        """
        Find concrete package versions for all the given ``InstallRequirement``\\ s
        and their recursive dependencies and return a set of pinned
        ``InstallRequirement``\\ s.

        Resolves constraints one round at a time, until they don't change
        anymore.

        :param max_rounds: break out of resolution process after the given number of rounds
            to prevent infinite loops (default is 10)
        """
        pass

    def _group_constraints(self, constraints: Iterable[InstallRequirement]) -> Iterator[InstallRequirement]:
        """
        Group constraints (remember, InstallRequirements!) by their key name.

        Then combine their SpecifierSets into a single InstallRequirement per
        package.  For example, given the following constraints:

            Django<1.9,>=1.4.2
            django~=1.5
            Flask~=0.7

        This will be combined into a single entry per package:

            django~=1.5,<1.9,>=1.4.2
            flask~=0.7

        """
        pass

    def _resolve_one_round(self) -> tuple[bool, set[InstallRequirement]]:
        """
        Resolve one level of the current constraints.

        This is achieved by finding the best match for each package
        in the repository and adding all requirements for those best
        package versions.  Some of these constraints may be new
        or updated.

        :returns: whether new constraints appeared in this round.  If no
            constraints were added or changed, this indicates a stable
            configuration.
        """
        pass

    def get_best_match(self, ireq: InstallRequirement) -> InstallRequirement:
        """
        Return a (pinned or editable) InstallRequirement.

        This indicates the best match to use for the given
        InstallRequirement (in the form of an InstallRequirement).

        Example:
        Given the constraint Flask>=0.10, may return Flask==0.10.1 at
        a certain moment in time.

        Pinned requirements will always return themselves, i.e.

            Flask==0.10.1 => Flask==0.10.1

        """
        pass

    def _iter_dependencies(self, ireq: InstallRequirement) -> Iterator[InstallRequirement]:
        """
        Emit all secondary dependencies for an ireq.

        Given a pinned, url, or editable InstallRequirement, collects all the
        secondary dependencies for them, either by looking them up in a local
        cache, or by reaching out to the repository.

        Editable requirements will never be looked up, as they may have
        changed at any time.
        """
        pass

    def _ireqs_of_dependencies(self, ireq: InstallRequirement, dependency_strings: list[str]) -> Iterator[InstallRequirement]:
        pass

class BacktrackingResolver(BaseResolver):
    """A wrapper for the backtracking (or 2020) resolver."""

    def __init__(self, constraints: Iterable[InstallRequirement], existing_constraints: dict[str, InstallRequirement], repository: BaseRepository, allow_unsafe: bool=False, unsafe_packages: set[str] | None=None, **kwargs: _t.Any) -> None:
        self.constraints = list(constraints)
        self.repository = repository
        self.allow_unsafe = allow_unsafe
        self.unsafe_packages = unsafe_packages or UNSAFE_PACKAGES
        options = self.options = self.repository.options
        self.session = self.repository.session
        self.finder = self.repository.finder
        self.command = self.repository.command
        self.unsafe_constraints: set[InstallRequirement] = set()
        self.existing_constraints = existing_constraints
        constraints_sets: collections.defaultdict[str, set[InstallRequirement]] = collections.defaultdict(set)
        for ireq in constraints:
            constraints_sets[key_from_ireq(ireq)].add(ireq)
        self._constraints_map = {ireq_key: combine_install_requirements(ireqs) for ireq_key, ireqs in constraints_sets.items()}
        options.deprecated_features_enabled = omit_list_value(options.deprecated_features_enabled, 'legacy-resolver')

    def resolve(self, max_rounds: int=10) -> set[InstallRequirement]:
        """
        Resolve given ireqs.

        Find concrete package versions for all the given InstallRequirements
        and their recursive dependencies.

        :returns: A set of pinned ``InstallRequirement``\\ s.
        """
        pass

    def _do_resolve(self, resolver: Resolver, compatible_existing_constraints: dict[str, InstallRequirement]) -> bool:
        """
        Resolve dependencies based on resolvelib ``Resolver``.

        :returns: :py:data:`True` on successful resolution, otherwise removes
            problematic requirements from existing constraints and
            returns :py:data:`False`.
        """
        pass

    def _get_install_requirements(self, resolver_result: Result) -> set[InstallRequirement]:
        """Return a set of install requirements from resolver results."""
        pass

    @staticmethod
    def _get_reverse_dependencies(resolver_result: Result) -> dict[str, set[str]]:
        pass

    def _get_install_requirement_from_candidate(self, candidate: Candidate, reverse_dependencies: dict[str, set[str]]) -> InstallRequirement | None:
        pass
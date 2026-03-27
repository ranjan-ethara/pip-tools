from __future__ import annotations
import contextlib
import hashlib
import itertools
import optparse
import os
import typing as _t
from collections.abc import Iterator
from contextlib import contextmanager
from shutil import rmtree
from click import progressbar
from pip._internal.cache import WheelCache
from pip._internal.commands import create_command
from pip._internal.commands.install import InstallCommand
from pip._internal.index.package_finder import PackageFinder
from pip._internal.models.candidate import InstallationCandidate
from pip._internal.models.index import PackageIndex
from pip._internal.models.link import Link
from pip._internal.models.wheel import Wheel
from pip._internal.network.session import PipSession
from pip._internal.operations.build.build_tracker import get_build_tracker
from pip._internal.req import InstallRequirement, RequirementSet
from pip._internal.utils.hashes import FAVORITE_HASH
from pip._internal.utils.logging import indent_log, setup_logging
from pip._internal.utils.misc import normalize_path
from pip._internal.utils.temp_dir import TempDirectory, global_tempdir_manager
from pip._internal.utils.urls import path_to_url, url_to_path
from pip._vendor.packaging.tags import Tag
from pip._vendor.packaging.version import _BaseVersion
from pip._vendor.requests import RequestException, Session
from .._compat import create_wheel_cache
from .._internal import _pip_api
from ..exceptions import NoCandidateFound
from ..logging import log
from ..utils import as_tuple, is_pinned_requirement, is_url_requirement, lookup_table
from .base import BaseRepository
FILE_CHUNK_SIZE = 4096

class FileStream(_t.NamedTuple):
    stream: _t.BinaryIO
    size: float | None

class PyPIRepository(BaseRepository):
    HASHABLE_PACKAGE_TYPES = {'bdist_wheel', 'sdist'}
    '\n    The PyPIRepository will use the provided Finder instance to lookup\n    packages.  Typically, it looks up packages on PyPI (the default implicit\n    config), but any other PyPI mirror can be used if index_urls is\n    changed/configured on the Finder.\n    '

    def __init__(self, pip_args: list[str], cache_dir: str):
        self._command: InstallCommand = create_command('install')
        options, _ = self.command.parse_args(pip_args)
        _pip_api.postprocess_cli_options(options)
        if options.cache_dir:
            options.cache_dir = normalize_path(options.cache_dir)
        options.require_hashes = False
        options.ignore_dependencies = False
        self._options: optparse.Values = options
        self._session = self.command._build_session(options)
        self._finder = self.command._build_package_finder(options=options, session=self.session)
        self._available_candidates_cache: dict[str, list[InstallationCandidate]] = {}
        self._dependencies_cache: dict[InstallRequirement, set[InstallRequirement]] = {}
        self._cache_dir = normalize_path(str(cache_dir))
        self._download_dir = os.path.join(self._cache_dir, 'pkgs')
        setup_logging(verbosity=log.verbosity - 1, no_color=self.options.no_color, user_log_file=self.options.log)

    def clear_caches(self) -> None:
        pass

    @property
    def options(self) -> optparse.Values:
        pass

    @property
    def session(self) -> PipSession:
        pass

    @property
    def finder(self) -> PackageFinder:
        pass

    def _clear_finder_cache(self) -> None:
        """Clear the cache of installation candidates."""
        pass

    @property
    def command(self) -> InstallCommand:
        """Return an install command instance."""
        pass

    def find_all_candidates(self, req_name: str) -> list[InstallationCandidate]:
        pass

    def find_best_match(self, ireq: InstallRequirement, prereleases: bool | None=None) -> InstallRequirement:
        """
        Returns a pinned InstallRequirement object that indicates the best match
        for the given InstallRequirement according to the external repository.
        """
        pass

    def resolve_reqs(self, download_dir: str | None, ireq: InstallRequirement, wheel_cache: WheelCache) -> set[InstallationCandidate]:
        pass

    def get_dependencies(self, ireq: InstallRequirement) -> set[InstallRequirement]:
        """
        Given a pinned, URL, or editable InstallRequirement, returns a set of
        dependencies (also InstallRequirements, but not necessarily pinned).
        They indicate the secondary dependencies for the given requirement.
        """
        pass

    def _get_project(self, ireq: InstallRequirement) -> _t.Any:
        """
        Return a dict of a project info from PyPI JSON API for a given
        InstallRequirement. Return None on HTTP/JSON error or if a package
        is not found on PyPI server.

        API reference: https://warehouse.readthedocs.io/api-reference/json/
        """
        pass

    def _get_download_path(self, ireq: InstallRequirement) -> str:
        """
        Determine the download dir location in a way which avoids name
        collisions.
        """
        pass

    def get_hashes(self, ireq: InstallRequirement) -> set[str]:
        """
        Given an InstallRequirement, return a set of hashes that represent all
        of the files for a given requirement. Unhashable requirements return an
        empty set. Unpinned requirements raise a TypeError.
        """
        pass

    def _get_req_hashes(self, ireq: InstallRequirement) -> set[str]:
        """
        Collects the hashes for all candidates satisfying the given InstallRequirement. Computes
        the hashes for the candidates that don't have one reported by their index.
        """
        pass

    def _get_hashes_from_pypi(self, ireq: InstallRequirement) -> dict[str, str]:
        """
        Builds a mapping from the release URLs to their hashes as reported by the PyPI JSON API
        for a given InstallRequirement.
        """
        pass

    def _get_matching_candidates(self, ireq: InstallRequirement) -> set[InstallationCandidate]:
        """
        Returns all candidates that satisfy the given InstallRequirement.
        """
        pass

    def _get_file_hash(self, link: Link) -> str:
        pass

    @contextmanager
    def allow_all_wheels(self) -> Iterator[None]:
        """
        Monkey patches pip.Wheel to allow wheels from all platforms and Python versions.

        This also saves the candidate cache and set a new one, or else the results from
        the previous non-patched calls will interfere.
        """
        pass

@contextmanager
def open_local_or_remote_file(link: Link, session: Session) -> Iterator[FileStream]:
    """
    Open local or remote file for reading.

    :type link: pip.index.Link
    :type session: requests.Session
    :raises ValueError: If link points to a local directory.
    :return: a context manager to a FileStream with the opened file-like object
    """
    pass

def candidate_version(candidate: InstallationCandidate) -> _BaseVersion:
    pass
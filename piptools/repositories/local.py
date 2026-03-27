from __future__ import annotations
import optparse
import typing as _t
from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from pip._internal.commands.install import InstallCommand
from pip._internal.index.package_finder import PackageFinder
from pip._internal.models.candidate import InstallationCandidate
from pip._internal.network.session import PipSession
from pip._internal.req import InstallRequirement
from pip._internal.utils.hashes import FAVORITE_HASH
from .._internal import _pip_api
from ..utils import as_tuple, key_from_ireq
from .base import BaseRepository
from .pypi import PyPIRepository

def ireq_satisfied_by_existing_pin(ireq: InstallRequirement, existing_pin: InstallationCandidate) -> bool:
    """
    Return :py:data:`True` if the given ``InstallRequirement`` is satisfied by the
    previously encountered version pin.
    """
    pass

class LocalRequirementsRepository(BaseRepository):
    """
    The LocalRequirementsRepository proxied the _real_ repository by first
    checking if a requirement can be satisfied by existing pins (i.e. the
    result of a previous compile step).

    In effect, if a requirement can be satisfied with a version pinned in the
    requirements file, we prefer that version over the best match found in
    PyPI.  This keeps updates to the requirements.txt down to a minimum.
    """

    def __init__(self, existing_pins: Mapping[str, InstallationCandidate], proxied_repository: PyPIRepository, reuse_hashes: bool=True):
        self._reuse_hashes = reuse_hashes
        self.repository = proxied_repository
        self.existing_pins = existing_pins

    @property
    def options(self) -> optparse.Values:
        pass

    @property
    def finder(self) -> PackageFinder:
        pass

    @property
    def session(self) -> PipSession:
        pass

    @property
    def command(self) -> InstallCommand:
        """Return an install command instance."""
        pass

    def clear_caches(self) -> None:
        pass

    def find_best_match(self, ireq: InstallRequirement, prereleases: bool | None=None) -> InstallationCandidate:
        pass

    def get_dependencies(self, ireq: InstallRequirement) -> set[InstallRequirement]:
        pass

    def get_hashes(self, ireq: InstallRequirement) -> set[str]:
        pass

    @contextmanager
    def allow_all_wheels(self) -> Iterator[None]:
        pass
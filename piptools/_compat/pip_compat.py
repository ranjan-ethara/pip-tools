from __future__ import annotations
import optparse
import pathlib
import typing as _t
import urllib.parse
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pip._internal.cache import WheelCache
from pip._internal.index.package_finder import PackageFinder
from pip._internal.metadata import BaseDistribution
from pip._internal.metadata.pkg_resources import Distribution as _PkgResourcesDist
from pip._internal.models.direct_url import DirectUrl
from pip._internal.models.link import Link
from pip._internal.network.session import PipSession
from pip._internal.req import InstallRequirement
from pip._internal.req import parse_requirements as _parse_requirements
from pip._internal.req.constructors import install_req_from_parsed_requirement
from pip._vendor.pkg_resources import Requirement
from .path_compat import relative_to_walk_up
if _t.TYPE_CHECKING:
    from pip._internal.metadata.importlib import Distribution as _ImportLibDist

    def canonicalize_name(name: str) -> str:
        pass
else:
    from pip._vendor.packaging.utils import canonicalize_name
from .._internal import _pip_api

@dataclass(frozen=True)
class Distribution:
    key: str
    version: str
    requires: Iterable[Requirement]
    direct_url: DirectUrl | None

    @classmethod
    def from_pip_distribution(cls, dist: BaseDistribution) -> Distribution:
        pass

    @classmethod
    def _from_pkg_resources(cls, dist: _PkgResourcesDist) -> Distribution:
        pass

    @classmethod
    def _from_importlib(cls, dist: _ImportLibDist) -> Distribution:
        """Mimic pkg_resources.Distribution.requires for the case of no
        extras.

        This doesn't fulfill that API's ``extras`` parameter but
        satisfies the needs of pip-tools.
        """
        pass

class FileLink(Link):
    """Wrapper for ``pip``'s ``Link`` class."""
    _url: str

    @property
    def file_path(self) -> str:
        pass

def parse_requirements(filename: str, session: PipSession, finder: PackageFinder | None=None, options: optparse.Values | None=None, constraint: bool=False, isolated: bool=False, comes_from_stdin: bool=False) -> Iterator[InstallRequirement]:
    pass

def _rewrite_comes_from_to_hardcoded_stdin_value(_: str, /) -> str:
    """Produce the hardcoded ``comes_from`` value for stdin."""
    pass

def _relativize_comes_from_location(original_comes_from: str, /) -> str:
    """
    Convert a ``comes_from`` path to a relative posix path.

    This is the rewrite rule used when ``-r`` or ``-c`` appears in
    ``comes_from`` data with an absolute path.

    The ``-r`` or ``-c`` qualifier is retained, the path is relativized
    with respect to the CWD, and the path is converted to posix style.
    """
    pass

def _normalize_comes_from_location(original_comes_from: str, /) -> str:
    """
    Convert a ``comes_from`` path to a posix-style path.

    This is the rewrite rule when ``-r`` or ``-c`` appears in ``comes_from``
    data and the input path was absolute, meaning we should not relativize the
    locations.

    The ``-r`` or ``-c`` qualifier is retained, and the path is converted to
    posix style.
    """
    pass

def _is_remote_pip_uri(value: str) -> bool:
    """
    Test a string to see if it is a URI treated as a remote file in ``pip``.
    Specifically this means that it's a 'file', 'http', or 'https' URI.

    The test is performed by trying a URL parse and reading the scheme.
    """
    pass

def create_wheel_cache(cache_dir: str, format_control: str | None=None) -> WheelCache:
    pass

def get_dev_pkgs() -> set[str]:
    pass
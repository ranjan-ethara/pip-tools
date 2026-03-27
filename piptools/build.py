from __future__ import annotations
import collections
import contextlib
import os
import pathlib
import sys
import tempfile
import typing as _t
from collections.abc import Iterator
from dataclasses import dataclass
from importlib import metadata as importlib_metadata
import build
import build.env
import pyproject_hooks
from pip._internal.req import InstallRequirement
from pip._internal.req.constructors import parse_req_from_line
from pip._vendor.packaging.markers import Marker
from pip._vendor.packaging.requirements import Requirement
from ._compat import _tomllib_compat
from ._internal import _pip_api
PYPROJECT_TOML = 'pyproject.toml'
_T = _t.TypeVar('_T')
if sys.version_info >= (3, 10):
    from importlib.metadata import PackageMetadata
else:

    class PackageMetadata(_t.Protocol):

        @_t.overload
        def get_all(self, name: str, failobj: None=None) -> list[_t.Any] | None:
            pass

        @_t.overload
        def get_all(self, name: str, failobj: _T) -> list[_t.Any] | _T:
            pass

@dataclass
class StaticProjectMetadata:
    extras: tuple[str, ...]
    requirements: tuple[InstallRequirement, ...]

@dataclass
class ProjectMetadata:
    extras: tuple[str, ...]
    requirements: tuple[InstallRequirement, ...]
    build_requirements: tuple[InstallRequirement, ...]

def maybe_statically_parse_project_metadata(src_file: pathlib.Path) -> StaticProjectMetadata | None:
    """
    Return the metadata for a project, if it can be statically parsed from ``pyproject.toml``.

    This function is typically significantly faster than invoking a build backend.
    Returns None if the project metadata cannot be statically parsed.
    """
    pass

def build_project_metadata(src_file: pathlib.Path, build_targets: tuple[str, ...], *, upgrade_packages: tuple[str, ...] | None=None, attempt_static_parse: bool, isolated: bool, quiet: bool) -> ProjectMetadata | StaticProjectMetadata:
    """
    Return the metadata for a project.

    First, optionally attempt to determine the metadata statically from the
    ``pyproject.toml`` file. This will not work if build_targets are specified,
    since we cannot determine build requirements statically.

    Uses the ``prepare_metadata_for_build_wheel`` hook for the wheel metadata
    if available, otherwise ``build_wheel``.

    Uses the ``prepare_metadata_for_build_{target}`` hook for each ``build_targets``
    if available.

    :param src_file: Project source file
    :param build_targets: A tuple of build targets to get the dependencies
                                of (``sdist`` or ``wheel`` or ``editable``).
    :param attempt_static_parse: Whether to attempt to statically parse the
                                 project metadata from ``pyproject.toml``.
                                 Cannot be used with ``build_targets``.
    :param isolated: Whether to run invoke the backend in the current
                     environment or to create an isolated one and invoke it
                     there.
    :param quiet: Whether to suppress the output of subprocesses.
    """
    pass

@contextlib.contextmanager
def _env_var(env_var_name: str, env_var_value: str, /) -> Iterator[None]:
    pass

@contextlib.contextmanager
def _temporary_constraints_file_set_for_pip(upgrade_packages: tuple[str, ...]) -> Iterator[None]:
    pass

@contextlib.contextmanager
def _create_project_builder(src_dir: pathlib.Path, *, upgrade_packages: tuple[str, ...] | None=None, isolated: bool, quiet: bool) -> Iterator[build.ProjectBuilder]:
    pass

def _build_project_wheel_metadata(builder: build.ProjectBuilder) -> PackageMetadata:
    pass

def _get_name(metadata: PackageMetadata) -> str:
    pass

def _prepare_requirements(metadata: PackageMetadata, src_file: pathlib.Path) -> Iterator[InstallRequirement]:
    pass

def _prepare_build_requirements(builder: build.ProjectBuilder, src_file: pathlib.Path, build_targets: tuple[str, ...], package_name: str) -> Iterator[InstallRequirement]:
    pass
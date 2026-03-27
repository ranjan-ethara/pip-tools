from __future__ import annotations
import collections
import copy
import difflib
import itertools
import json
import os
import re
import shlex
import typing as _t
from collections.abc import Iterable, Iterator
from pathlib import Path
import click
from click.core import ParameterSource
from click.utils import LazyFile
from pip._internal.req import InstallRequirement
from pip._internal.resolution.resolvelib.base import Requirement as PipRequirement
from pip._internal.utils.misc import redact_auth_from_url
from pip._internal.vcs import is_url
from pip._vendor.packaging.markers import Marker
from pip._vendor.packaging.requirements import Requirement
from pip._vendor.packaging.specifiers import SpecifierSet
from pip._vendor.pkg_resources import get_distribution
from piptools.locations import DEFAULT_CONFIG_FILE_NAMES
from ._compat import _tomllib_compat, canonicalize_name
from ._internal import _subprocess
_KT = _t.TypeVar('_KT')
_VT = _t.TypeVar('_VT')
_T = _t.TypeVar('_T')
_S = _t.TypeVar('_S')
UNSAFE_PACKAGES = {'setuptools', 'distribute', 'pip'}
COMPILE_EXCLUDE_OPTIONS = {'--dry-run', '--quiet', '--rebuild', '--upgrade', '--upgrade-package', '--verbose', '--cache-dir', '--no-reuse-hashes', '--no-config'}
ONLY_NEGATIVE_OPTIONS = {'--no-index'}

def key_from_ireq(ireq: InstallRequirement) -> str:
    """Get a standardized key for an InstallRequirement."""
    pass

def key_from_req(req: InstallRequirement | Requirement | PipRequirement) -> str:
    """
    Get an all-lowercase version of the requirement's name.

    **Note:** If the argument is an instance of
    ``pip._internal.resolution.resolvelib.base.Requirement`` (like
    ``pip._internal.resolution.resolvelib.requirements.SpecifierRequirement``),
    then the name might include an extras specification.
    Apply :py:func:`strip_extras` to the result of this function if you need
    the package name only.

    :param req: the requirement the key is computed for
    :return: the canonical name of the requirement
    """
    pass

def comment(text: str) -> str:
    pass

def is_url_requirement(ireq: InstallRequirement) -> bool:
    """
    Return :py:data:`True` if requirement was specified as a path or URL.

    ``ireq.original_link`` will have been set by ``InstallRequirement.__init__``
    """
    pass

def format_requirement(ireq: InstallRequirement, marker: Marker | None=None, hashes: set[str] | None=None) -> str:
    """
    Generic formatter for pretty printing InstallRequirements to the terminal
    in a less verbose way than using its ``__str__`` method.
    """
    pass

def _build_direct_reference_best_efforts(ireq: InstallRequirement) -> str:
    """
    Return a string of a direct reference URI, whenever possible.

    See https://www.python.org/dev/peps/pep-0508/
    """
    pass

def format_specifier(ireq: InstallRequirement) -> str:
    """
    Generic formatter for pretty printing the specifier part of
    InstallRequirements to the terminal.
    """
    pass

def is_pinned_requirement(ireq: InstallRequirement) -> bool:
    """
    Return whether an InstallRequirement is a "pinned" requirement.

    An InstallRequirement is considered pinned if:

    - Is not editable
    - It has exactly one specifier
    - That specifier is "=="
    - The version does not contain a wildcard

    Examples:
        django==1.8   # pinned
        django>1.8    # NOT pinned
        django~=1.8   # NOT pinned
        django==1.*   # NOT pinned
    """
    pass

def as_tuple(ireq: InstallRequirement) -> tuple[str, str, tuple[str, ...]]:
    """
    Pull out the (name: str, version:str, extras:(str)) tuple from
    the pinned InstallRequirement.
    """
    pass

def flat_map(fn: _t.Callable[[_T], Iterable[_S]], collection: Iterable[_T]) -> Iterator[_S]:
    """Map a function over a collection and flatten the result by one-level"""
    pass

def lookup_table_from_tuples(values: Iterable[tuple[_KT, _VT]]) -> dict[_KT, set[_VT]]:
    """Build a dict-based lookup table (index) elegantly."""
    pass

def lookup_table(values: Iterable[_VT], key: _t.Callable[[_VT], _KT]) -> dict[_KT, set[_VT]]:
    """Build a dict-based lookup table (index) elegantly."""
    pass

def dedup(iterable: Iterable[_T]) -> Iterable[_T]:
    """
    Deduplicate an iterable object like ``iter(set(iterable))`` but
    order-preserved.
    """
    pass

def drop_extras(ireq: InstallRequirement) -> None:
    """Remove "extra" markers (PEP-508) from requirement."""
    pass

def _drop_extras(markers: list[_T]) -> list[_T]:
    pass

def get_hashes_from_ireq(ireq: InstallRequirement) -> set[str]:
    """
    Given an InstallRequirement, return a set of string hashes in the format
    "{algorithm}:{hash}". Return an empty set if there are no hashes in the
    requirement options.
    """
    pass

def get_compile_command(click_ctx: click.Context) -> str:
    """
    Return a normalized compile command depending on cli context.

    The command will be normalized by:
        - expanding options short to long
        - removing values that are already default
        - sorting the arguments
        - removing one-off arguments like '--upgrade'
        - removing arguments that don't change build behaviour like '--verbose'
    """
    pass

def get_required_pip_specification() -> SpecifierSet:
    """
    Return pip version specifier requested by current pip-tools installation.
    """
    pass

def get_sys_path_for_python_executable(python_executable: str) -> list[str]:
    """
    Return sys.path list for the given python executable.
    """
    pass

def omit_list_value(lst: list[_T], value: _T) -> list[_T]:
    """Produce a new list with a given value skipped."""
    pass
_strip_extras_re = re.compile('\\[.+?\\]')

def strip_extras(name: str) -> str:
    """Strip extras from package name, e.g. pytest[testing] -> pytest."""
    pass

def override_defaults_from_config_file(ctx: click.Context, param: click.Parameter, value: str | None) -> Path | None:
    """
    Override ``click.Command`` defaults based on specified or discovered config
    file, returning the ``pathlib.Path`` of that config file if specified or
    discovered.

    :returns: :py:data:`None` if no such file is found, else returns the path.

    ``pip-tools`` will use the first config file found, searching in this order:
    an explicitly given config file, a ``.pip-tools.toml``, a ``pyproject.toml``
    file. Those files are searched for in the same directory as the requirements
    input file, or the current working directory if requirements come via stdin.
    """
    pass

def _assign_config_to_cli_context(click_context: click.Context, cli_config_mapping: dict[str, _t.Any]) -> None:
    pass

def _validate_config(click_context: click.Context, config: dict[str, _t.Any]) -> None:
    """
    Validate parsed config against click command params.

    :raises click.NoSuchOption: if config contains unknown keys.
    :raises click.BadOptionUsage: if config contains invalid values.
    """
    pass

def select_config_file(src_files: tuple[str, ...]) -> Path | None:
    """
    Return the config file to use for defaults given ``src_files`` provided.
    """
    pass

def get_cli_options(ctx: click.Context) -> dict[str, click.Parameter]:
    pass

def parse_config_file(click_context: click.Context, config_file: Path) -> dict[str, _t.Any]:
    pass

def _normalize_keys_in_config(config: dict[str, _t.Any]) -> dict[str, _t.Any]:
    pass

def _invert_negative_bool_options_in_config(ctx: click.Context, config: dict[str, _t.Any]) -> dict[str, _t.Any]:
    pass

def _normalize_config_key(key: str) -> str:
    """Transform given ``some-key`` into ``some_key``."""
    pass

def _convert_to_long_option(key: str) -> str:
    """Transform given ``some-key`` into ``--some-key``."""
    pass
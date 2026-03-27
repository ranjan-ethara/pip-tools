from __future__ import annotations
import itertools
import os
import shlex
import shutil
import sys
import typing as _t
from pathlib import Path
import click
from pip._internal.commands import create_command
from pip._internal.commands.install import InstallCommand
from pip._internal.index.package_finder import PackageFinder
from pip._internal.metadata import get_environment
from .. import sync
from .._compat import Distribution, parse_requirements
from .._internal import _pip_api
from ..exceptions import PipToolsError
from ..logging import log
from ..repositories import PyPIRepository
from ..utils import flat_map, get_required_pip_specification, get_sys_path_for_python_executable
from . import options
from ._deprecations import filter_deprecated_pip_args
DEFAULT_REQUIREMENTS_FILE = 'requirements.txt'
SYNC_EPILOG = '\x08\nExamples:\n\x08\n    Synchronize environment with requirements.txt:\n    $ pip-sync\n\x08\n    Synchronize with multiple requirements files:\n    $ pip-sync requirements.txt dev.txt\n\x08\n    Preview what would be installed or uninstalled:\n    $ pip-sync --dry-run\n\x08\n    Ask for confirmation before making changes:\n    $ pip-sync --ask\n'

@click.command(name='pip-sync')
@options.help_option(epilog=SYNC_EPILOG)
@options.version
@options.ask
@options.dry_run
@options.force
@options.find_links
@options.index_url
@options.extra_index_url
@options.trusted_host
@options.no_index
@options.python_executable
@options.verbose
@options.quiet
@options.user
@options.cert
@options.client_cert
@options.src_files
@options.pip_args
@options.config
@options.no_config
def cli(ask: bool, dry_run: bool, force: bool, find_links: tuple[str, ...], index_url: str | None, extra_index_url: tuple[str, ...], trusted_host: tuple[str, ...], no_index: bool, python_executable: str | None, verbose: int, quiet: int, user_only: bool, cert: str | None, client_cert: str | None, src_files: tuple[str, ...], pip_args_str: str | None, config: Path | None, no_config: bool) -> None:
    """Synchronize virtual environment with requirements.txt."""
    pass

def _validate_python_executable(python_executable: str) -> None:
    """
    Validates incoming python_executable argument passed to CLI.
    """
    pass

def _compose_install_flags(finder: PackageFinder, no_index: bool, index_url: str | None, extra_index_url: tuple[str, ...], trusted_host: tuple[str, ...], find_links: tuple[str, ...], user_only: bool, cert: str | None, client_cert: str | None) -> list[str]:
    """
    Compose install flags with the given finder and CLI options.
    """
    pass

def _get_installed_distributions(local_only: bool=True, user_only: bool=False, paths: list[str] | None=None) -> list[Distribution]:
    """Return a list of installed Distribution objects."""
    pass
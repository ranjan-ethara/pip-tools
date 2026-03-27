from __future__ import annotations
import itertools
import os
import shlex
import sys
import typing as _t
from pathlib import Path
import click
from build import BuildBackendException
from click.utils import LazyFile, safecall
from pip._internal.req import InstallRequirement
from pip._internal.utils.misc import redact_auth_from_url
from .._compat import canonicalize_name, parse_requirements, tempfile_compat
from .._internal import _pip_api
from ..build import ProjectMetadata, build_project_metadata
from ..cache import DependencyCache
from ..exceptions import NoCandidateFound, PipToolsError
from ..logging import log
from ..repositories import LocalRequirementsRepository, PyPIRepository
from ..repositories.base import BaseRepository
from ..resolver import BacktrackingResolver, LegacyResolver
from ..utils import dedup, drop_extras, is_pinned_requirement, key_from_ireq
from ..writer import OutputWriter
from . import options
from ._deprecations import filter_deprecated_pip_args
from .options import BuildTargetT
DEFAULT_REQUIREMENTS_FILES = ('requirements.in', 'setup.py', 'pyproject.toml', 'setup.cfg')
DEFAULT_REQUIREMENTS_FILE = 'requirements.in'
DEFAULT_REQUIREMENTS_OUTPUT_FILE = 'requirements.txt'
METADATA_FILENAMES = frozenset({'setup.py', 'setup.cfg', 'pyproject.toml'})

def _determine_linesep(strategy: str='preserve', filenames: tuple[str, ...]=()) -> str:
    """
    Determine and return linesep string for OutputWriter to use.

    Valid strategies: "LF", "CRLF", "native", "preserve"
    When preserving, files are checked in order for existing newlines.
    """
    pass
COMPILE_EPILOG = '\x08\nExamples:\n\x08\n    Compile requirements.in to requirements.txt:\n    $ pip-compile\n\x08\n    Upgrade all packages to their latest versions:\n    $ pip-compile --upgrade\n\x08\n    Upgrade specific packages:\n    $ pip-compile -P django -P requests\n\x08\n    Include package hashes for extra security:\n    $ pip-compile --generate-hashes\n\x08\n    Compile with optional extras:\n    $ pip-compile --extra dev pyproject.toml\n'

@click.command(name='pip-compile')
@click.pass_context
@options.help_option(epilog=COMPILE_EPILOG)
@options.version
@options.color
@options.verbose
@options.quiet
@options.dry_run
@options.pre
@options.rebuild
@options.extra
@options.all_extras
@options.find_links
@options.index_url
@options.no_index
@options.extra_index_url
@options.cert
@options.client_cert
@options.trusted_host
@options.header
@options.emit_trusted_host
@options.annotate
@options.annotation_style
@options.upgrade
@options.upgrade_package
@options.output_file
@options.newline
@options.allow_unsafe
@options.strip_extras
@options.generate_hashes
@options.reuse_hashes
@options.max_rounds
@options.src_files
@options.build_isolation
@options.emit_find_links
@options.cache_dir
@options.pip_args
@options.resolver
@options.emit_index_url
@options.emit_options
@options.unsafe_package
@options.config
@options.no_config
@options.constraint
@options.build_deps_for
@options.all_build_deps
@options.only_build_deps
def cli(ctx: click.Context, color: bool | None, verbose: int, quiet: int, dry_run: bool, pre: bool, rebuild: bool, extras: tuple[str, ...], all_extras: bool, find_links: tuple[str, ...], index_url: str, no_index: bool, extra_index_url: tuple[str, ...], cert: str | None, client_cert: str | None, trusted_host: tuple[str, ...], header: bool, emit_trusted_host: bool, annotate: bool, annotation_style: str, upgrade: bool, upgrade_packages: tuple[str, ...], output_file: LazyFile | _t.IO[_t.Any] | None, newline: str, allow_unsafe: bool, strip_extras: bool | None, generate_hashes: bool, reuse_hashes: bool, src_files: tuple[str, ...], max_rounds: int, build_isolation: bool, emit_find_links: bool, cache_dir: str, pip_args_str: str | None, resolver_name: str, emit_index_url: bool, emit_options: bool, unsafe_package: tuple[str, ...], config: Path | None, no_config: bool, constraint: tuple[str, ...], build_deps_targets: tuple[BuildTargetT, ...], all_build_deps: bool, only_build_deps: bool) -> None:
    """
    Compile requirements.txt from source files.

    Valid sources are requirements.in, pyproject.toml, setup.cfg,
    or setup.py specs.
    """
    pass
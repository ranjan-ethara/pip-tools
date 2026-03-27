from __future__ import annotations
import contextlib
import io
import os
import re
import sys
import types
import typing as _t
from collections.abc import Iterable, Iterator
from itertools import chain
from click import unstyle
from click.core import Context
from pip._internal.models.format_control import FormatControl
from pip._internal.req.req_install import InstallRequirement
from pip._vendor.packaging.markers import Marker
from ._compat import canonicalize_name
from .logging import log
from .utils import comment, dedup, format_requirement, get_compile_command, key_from_ireq, strip_extras
if sys.version_info >= (3, 11):
    from typing import Self as _t_Self
else:
    from typing_extensions import Self as _t_Self
MESSAGE_UNHASHED_PACKAGE = comment('# WARNING: pip install will require the following package to be hashed.\n# Consider using a hashable URL like https://github.com/jazzband/pip-tools/archive/SOMECOMMIT.zip')
MESSAGE_UNSAFE_PACKAGES_UNPINNED = comment('# WARNING: The following packages were not pinned, but pip requires them to be\n# pinned when the requirements file includes hashes and the requirement is not\n# satisfied by a package already installed. Consider using the --allow-unsafe flag.')
MESSAGE_UNSAFE_PACKAGES = comment('# The following packages are considered to be unsafe in a requirements file:')
MESSAGE_UNINSTALLABLE = 'The generated requirements file may be rejected by pip install. See # WARNING lines for details.'
strip_comes_from_line_re = re.compile(' \\(line \\d+\\)$')

def _comes_from_as_string(comes_from: str | InstallRequirement) -> str:
    pass

def annotation_style_split(required_by: set[str]) -> str:
    pass

def annotation_style_line(required_by: set[str]) -> str:
    pass

class OutputWriter:

    def __init__(self, dst_file: _t.BinaryIO, click_ctx: Context, dry_run: bool, emit_header: bool, emit_index_url: bool, emit_trusted_host: bool, annotate: bool, annotation_style: str, strip_extras: bool, generate_hashes: bool, default_index_url: str, index_urls: Iterable[str], trusted_hosts: Iterable[str], format_control: FormatControl, linesep: str, allow_unsafe: bool, find_links: list[str], emit_find_links: bool, emit_options: bool) -> None:
        self.dst_file = dst_file
        self.click_ctx = click_ctx
        self.dry_run = dry_run
        self.emit_header = emit_header
        self.emit_index_url = emit_index_url
        self.emit_trusted_host = emit_trusted_host
        self.annotate = annotate
        self.annotation_style = annotation_style
        self.strip_extras = strip_extras
        self.generate_hashes = generate_hashes
        self.default_index_url = default_index_url
        self.index_urls = index_urls
        self.trusted_hosts = trusted_hosts
        self.format_control = format_control
        self.linesep = linesep
        self.allow_unsafe = allow_unsafe
        self.find_links = find_links
        self.emit_find_links = emit_find_links
        self.emit_options = emit_options

    def _sort_key(self, ireq: InstallRequirement) -> tuple[bool, str]:
        pass

    def write_header(self) -> Iterator[str]:
        pass

    def write_index_options(self) -> Iterator[str]:
        pass

    def write_trusted_hosts(self) -> Iterator[str]:
        pass

    def write_format_controls(self) -> Iterator[str]:
        pass

    def write_find_links(self) -> Iterator[str]:
        pass

    def write_flags(self) -> Iterator[str]:
        pass

    def _iter_lines(self, results: set[InstallRequirement], unsafe_requirements: set[InstallRequirement], unsafe_packages: set[str], markers: dict[str, Marker], hashes: dict[InstallRequirement, set[str]] | None=None) -> Iterator[str]:
        pass

    def write(self, results: set[InstallRequirement], unsafe_requirements: set[InstallRequirement], unsafe_packages: set[str], markers: dict[str, Marker], hashes: dict[InstallRequirement, set[str]] | None) -> None:
        pass

    def _format_requirement(self, ireq: InstallRequirement, marker: Marker | None=None, hashes: dict[InstallRequirement, set[str]] | None=None) -> str:
        pass

class _LineWriter(_t.Protocol):

    def __call__(self, line: str) -> None:
        ...

def _dry_run_line_writer(line: str) -> None:
    pass

class _FileLineWriter:

    def __init__(self, dst_file: _t.BinaryIO, linesep: str) -> None:
        self.dst_file = io.TextIOWrapper(dst_file, encoding='utf8', newline=linesep, line_buffering=True)

    def __call__(self, line: str) -> None:
        log.info(line)
        self.dst_file.write(unstyle(line))
        self.dst_file.write('\n')

    def __enter__(self) -> _t_Self:
        return self

    def __exit__(self, exc_type: type[BaseException] | None, exc_val: BaseException | None, exc_tb: types.TracebackType | None) -> None:
        self.dst_file.detach()
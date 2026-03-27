from __future__ import annotations
import contextlib
import logging
import sys
import typing as _t
from collections.abc import Iterator
import click
logging.basicConfig()

class LogContext:
    stream = sys.stderr

    def __init__(self, verbosity: int=0, indent_width: int=2):
        self.verbosity = self._initial_verbosity = verbosity
        self.current_indent = self._initial_indent = 0
        self._indent_width = self._initial_indent_width = indent_width

    def log(self, message: str, *args: _t.Any, **kwargs: _t.Any) -> None:
        pass

    def debug(self, message: str, *args: _t.Any, **kwargs: _t.Any) -> None:
        pass

    def info(self, message: str, *args: _t.Any, **kwargs: _t.Any) -> None:
        pass

    def warning(self, message: str, *args: _t.Any, **kwargs: _t.Any) -> None:
        pass

    def error(self, message: str, *args: _t.Any, **kwargs: _t.Any) -> None:
        pass

    def _indent(self) -> None:
        pass

    def _dedent(self) -> None:
        pass

    @contextlib.contextmanager
    def indentation(self) -> Iterator[None]:
        """
        Increase indentation.
        """
        pass

    def reset(self) -> None:
        """Reset logger to initial state."""
        pass
log = LogContext()
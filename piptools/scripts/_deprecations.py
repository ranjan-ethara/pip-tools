"""Module to deprecate script arguments."""
from __future__ import annotations
from .._internal import _pip_api
from ..logging import log

def filter_deprecated_pip_args(args: list[str]) -> list[str]:
    """
    Warn about and drop pip args that are no longer supported by pip.

    Currently drops:

    - ``--use-pep517``
    - ``--no-use-pep517``
    - ``--global-option``
    - ``--build-option``
    """
    pass
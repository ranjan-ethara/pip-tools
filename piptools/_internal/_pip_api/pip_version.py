from __future__ import annotations
import pip
from pip._vendor.packaging.version import Version
from pip._vendor.packaging.version import parse as parse_version
from .. import _subprocess
PIP_VERSION = parse_version(pip.__version__)
PIP_VERSION_TUPLE: tuple[int, ...] = tuple(map(int, PIP_VERSION.base_version.split('.')))
PIP_VERSION_MAJOR_MINOR: tuple[int, int] = PIP_VERSION_TUPLE[:2]

def get_pip_version_for_python_executable(python_executable: str) -> Version:
    """Return pip version for the given python executable."""
    pass
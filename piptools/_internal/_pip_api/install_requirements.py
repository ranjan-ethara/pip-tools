from __future__ import annotations
import copy
import typing as _t
from pip._internal.req import InstallRequirement
from pip._internal.req.constructors import install_req_from_line
from pip._vendor.packaging.utils import canonicalize_name
from pip._vendor.packaging.version import Version
from . import pip_version as _pip_version

def create_install_requirement(name: str, version: str | Version, ireq: InstallRequirement) -> InstallRequirement:
    pass

def create_install_requirement_from_line(*args: _t.Any, **kwargs: _t.Any) -> InstallRequirement:
    pass

def copy_install_requirement(template: InstallRequirement, **extra_kwargs: _t.Any) -> InstallRequirement:
    """Make a copy of a template ``InstallRequirement`` with extra kwargs."""
    pass
from __future__ import annotations

from importlib import import_module
from importlib.metadata import PackageNotFoundError, version
from typing import TYPE_CHECKING

try:
    __version__ = version("inpsPyPI")
except PackageNotFoundError:
    __version__ = "0+unknown"

_MODULE_EXPORTS = {
    "easy_sql": ("EasySQL", "Table", "InsertBuilder", "WhereBuilder"),
}
_EXPORTS = {name: mod for mod, names in _MODULE_EXPORTS.items() for name in names}
__all__ = sorted(_EXPORTS)


def __getattr__(name: str):
    try:
        module = import_module(f".{_EXPORTS[name]}", __name__)
    except KeyError:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}") from None
    value = getattr(module, name)
    globals()[name] = value
    return value


def __dir__():
    return sorted(set(globals()) | set(__all__))


if TYPE_CHECKING:
    from .easy_sql import EasySQL, Table, InsertBuilder, WhereBuilder

# changes:
# - updated EasySQL so crud works perfectly

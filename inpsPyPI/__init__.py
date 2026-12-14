from __future__ import annotations

from importlib import import_module
from importlib.metadata import PackageNotFoundError, version
from typing import TYPE_CHECKING

try:
    __version__ = version("inpsPyPI")
except PackageNotFoundError:
    __version__ = "0+unknown"

_MODULE_EXPORTS = {
    "check": ("Check", "EmailDomainValidator"),
    "convert": ("Convert",),
    "easy_sql": ("EasySQL",),
    "excellent_reader": (
        "get_n_column_from_all_sheets",
        "get_first_column_from_all_sheets",
        "get_n_column_from_sheet_index",
        "get_first_column_from_sheet_index",
        "set_n_column_from_all_sheets",
        "set_first_column_from_all_sheets",
        "set_n_column_from_sheet_index",
        "set_first_column_from_sheet_index",
    ),
    "simple_file_handler": ("SimpleFileHandler",),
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
    from .check import Check, EmailDomainValidator
    from .convert import Convert
    from .easy_sql import EasySQL
    from .excellent_reader import (
        get_first_column_from_all_sheets,
        get_first_column_from_sheet_index,
        get_n_column_from_all_sheets,
        get_n_column_from_sheet_index,
        set_first_column_from_all_sheets,
        set_first_column_from_sheet_index,
        set_n_column_from_all_sheets,
        set_n_column_from_sheet_index,
    )
    from .simple_file_handler import SimpleFileHandler

# changes:
# - refactor AI generated code

"""inpsPyPI: lazy top-level exports so `import inpsPyPI` is nearly free."""
from __future__ import annotations

from importlib import import_module
from importlib.metadata import PackageNotFoundError, version
from typing import TYPE_CHECKING

try:
    __version__ = version("inpsPyPI")
except PackageNotFoundError:  # running from a source checkout
    __version__ = "0+unknown"

_MODULE_EXPORTS = {
    "builder_for_flask_jsonify": ("bake",),
    "calculator": ("AreaCalculator", "CollatzCalculator"),
    "check": ("Check", "EmailDomainValidator"),
    "cipher": ("Cipher",),
    "convert": ("Convert",),
    "dictionarily": ("Dictionarily",),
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
    "memory": ("Memory",),
    "simple_file_handler": ("SimpleFileHandler",),
    "sort": (
        "bubble_sort",
        "cocktail_shaker_sort",
        "odd_even_sort",
        "selection_sort",
        "insertion_sort",
        "shellsort",
        "quicksort",
        "merge_sort",
        "heapsort",
        "introsort",
        "timsort",
        "counting_sort",
        "bucket_sort_uniform",
        "pigeonhole_sort",
        "patience_sorting",
        "bogosort",
        "bead_sort",
    ),
    "stackily": ("Stackily",),
}
_EXPORTS = {name: mod for mod, names in _MODULE_EXPORTS.items() for name in names}
__all__ = sorted(_EXPORTS)


def __getattr__(name: str):
    # PEP 562: import the owning module only when a name is first used.
    # `from inpsPyPI import sort` still works: Python falls back to the submodule.
    try:
        module = import_module(f".{_EXPORTS[name]}", __name__)
    except KeyError:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}") from None
    value = getattr(module, name)
    globals()[name] = value  # cache so __getattr__ runs once per name
    return value


def __dir__():
    return sorted(set(globals()) | set(__all__))


if TYPE_CHECKING:  # keeps IDE autocomplete / mypy working
    from .builder_for_flask_jsonify import bake
    from .calculator import AreaCalculator, CollatzCalculator
    from .check import Check, EmailDomainValidator
    from .cipher import Cipher
    from .convert import Convert
    from .dictionarily import Dictionarily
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
    from .memory import Memory
    from .simple_file_handler import SimpleFileHandler
    from .sort import (
        bead_sort,
        bogosort,
        bubble_sort,
        bucket_sort_uniform,
        cocktail_shaker_sort,
        counting_sort,
        heapsort,
        insertion_sort,
        introsort,
        merge_sort,
        odd_even_sort,
        patience_sorting,
        pigeonhole_sort,
        quicksort,
        selection_sort,
        shellsort,
        timsort,
    )
    from .stackily import Stackily

# To run unit tests: python -m pytest   (or: python -m unittest discover tests)

# changes:
# - Lazy imports, optional openpyxl, input validation, faster sorting and ciphers
# - Breaking: excellent_reader raises errors, sorts never mutate input, test_method removed

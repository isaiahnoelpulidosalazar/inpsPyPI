from .builder_for_flask_jsonify import bake
from .calculator import (
    AreaCalculator,
    CollatzCalculator
)
from .check import Check
from .cipher import Cipher
from .convert import Convert
from .dictionarily import Dictionarily
from .easy_sql import EasySQL
from .excellent_reader import (
    get_n_column_from_all_sheets,
    get_first_column_from_all_sheets,
    get_n_column_from_sheet_index,
    get_first_column_from_sheet_index,
    set_n_column_from_all_sheets,
    set_first_column_from_all_sheets,
    set_n_column_from_sheet_index,
    set_first_column_from_sheet_index
)
from .memory import Memory
from .simple_file_handler import SimpleFileHandler
from .sort import (
    bubble_sort,
    cocktail_shaker_sort,
    odd_even_sort,
    selection_sort,
    insertion_sort,
    shellsort,
    quicksort,
    merge_sort,
    heapsort,
    introsort,
    timsort,
    counting_sort,
    bucket_sort_uniform,
    pigeonhole_sort,
    patience_sorting,
    bogosort,
    bead_sort,
)
from .stackily import Stackily
from .test import test_method

__all__ = [
    "AreaCalculator",
    "CollatzCalculator",
    "bake",
    "Check",
    "Cipher",
    "Convert",
    "Dictionarily",
    "EasySQL",
    "get_n_column_from_all_sheets",
    "get_first_column_from_all_sheets",
    "get_n_column_from_sheet_index",
    "get_first_column_from_sheet_index",
    "set_n_column_from_all_sheets",
    "set_first_column_from_all_sheets",
    "set_n_column_from_sheet_index",
    "set_first_column_from_sheet_index",
    "Memory",
    "SimpleFileHandler",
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
    "Stackily",
    "test_method"
]

# To run unit tests, use the following command:
# python -m unittest test_all.py

# To run unit tests without print statements, use the following command:
# python -m unittest -b test_all.py

# changes:
# - update area_calculator to general calculator with other functions
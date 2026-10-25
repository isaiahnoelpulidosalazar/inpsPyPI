"""Read/write column data in .xlsx files. Requires: pip install inpsPyPI[excel]

Errors (FileNotFoundError, IndexError, ...) propagate to the caller instead of
being printed and swallowed.
"""
from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

try:
    import openpyxl
    from openpyxl.utils import column_index_from_string
except ImportError as exc:  # openpyxl is an optional extra
    raise ImportError(
        "excellent_reader needs openpyxl: pip install inpsPyPI[excel]"
    ) from exc


def _col_index(column: int | str) -> int:
    return column if isinstance(column, int) else column_index_from_string(str(column).upper())


@contextmanager
def _open(path: str, *, write: bool = False) -> Iterator["openpyxl.Workbook"]:
    # read_only is much faster/lighter; wb.close() always runs (no file-handle leak).
    wb = openpyxl.load_workbook(path, read_only=not write)
    try:
        yield wb
        if write:
            wb.save(path)  # only reached if no exception occurred
    finally:
        wb.close()


def _sheet_names(wb, index: int | None) -> list[str]:
    return wb.sheetnames if index is None else [wb.sheetnames[index]]


def _read_column(ws, col: int, skip_rows: int) -> list[str]:
    rows = ws.iter_rows(min_row=skip_rows + 1, min_col=col, max_col=col, values_only=True)
    # None -> "" instead of the literal string "NONE"
    return ["" if v is None else str(v).upper() for (v,) in rows]


def _write_column(ws, col: int, value, skip_rows: int) -> None:
    start = skip_rows + 1
    if isinstance(value, (list, tuple)):
        for offset, v in enumerate(value):
            ws.cell(row=start + offset, column=col, value=v)
    else:
        for row in range(start, max(ws.max_row, start) + 1):
            ws.cell(row=row, column=col, value=value)


def _get(excel_file, column, index, skip_rows) -> dict[str, list[str]]:
    col = _col_index(column)
    with _open(excel_file) as wb:
        return {n.upper(): _read_column(wb[n], col, skip_rows) for n in _sheet_names(wb, index)}


def _set(excel_file, column, index, value, skip_rows) -> bool:
    col = _col_index(column)
    with _open(excel_file, write=True) as wb:
        for n in _sheet_names(wb, index):
            _write_column(wb[n], col, value, skip_rows)
    return True  # kept for backwards compatibility


def get_n_column_from_sheet_index(excel_file, index, column, skip_rows=2):
    return _get(excel_file, column, index, skip_rows)


def get_first_column_from_sheet_index(excel_file, index, skip_rows=2):
    return _get(excel_file, "A", index, skip_rows)


def get_n_column_from_all_sheets(excel_file, column, skip_rows=2):
    return _get(excel_file, column, None, skip_rows)


def get_first_column_from_all_sheets(excel_file, skip_rows=2):
    return _get(excel_file, "A", None, skip_rows)


def set_n_column_from_sheet_index(excel_file, index, column, value, skip_rows=2):
    return _set(excel_file, column, index, value, skip_rows)


def set_first_column_from_sheet_index(excel_file, index, value, skip_rows=2):
    return _set(excel_file, "A", index, value, skip_rows)


def set_n_column_from_all_sheets(excel_file, column, value, skip_rows=2):
    return _set(excel_file, column, None, value, skip_rows)


def set_first_column_from_all_sheets(excel_file, value, skip_rows=2):
    return _set(excel_file, "A", None, value, skip_rows)

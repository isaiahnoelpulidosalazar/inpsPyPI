from __future__ import annotations

import re
import sqlite3
from collections.abc import Iterator, Sequence
from contextlib import closing, contextmanager

_IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_COLUMN_TYPE = re.compile(r"[\w ()',.\-]+")  # e.g. "INTEGER PRIMARY KEY", "TEXT DEFAULT 'x'"


def _ident(name: str) -> str:
    """Validate + quote an identifier. Placeholders can't parameterize identifiers."""
    if not _IDENT.fullmatch(name):
        raise ValueError(f"Invalid SQL identifier: {name!r}")
    return f'"{name}"'


class EasySQL:
    def __init__(self, dbname: str):
        self.db_path = f"{dbname}.db"

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        with closing(sqlite3.connect(self.db_path)) as conn:
            with conn:  # commit on success, rollback on error
                yield conn

    def _execute(self, query: str, params: Sequence = (), fetch: bool = False):
        with self._connection() as conn:
            cur = conn.execute(query, params)
            return cur.fetchall() if fetch else None

    def create_table(self, table_name: str, columns: dict[str, str]) -> None:
        for t in columns.values():
            if not _COLUMN_TYPE.fullmatch(t):
                raise ValueError(f"Invalid column definition: {t!r}")
        cols = ", ".join(f"{_ident(k)} {v}" for k, v in columns.items())
        self._execute(f"CREATE TABLE IF NOT EXISTS {_ident(table_name)} ({cols})")

    def get_table_values(self, table_name: str):
        return self._execute(f"SELECT * FROM {_ident(table_name)}", fetch=True)

    def print_table(self, table_name: str) -> None:
        rows = self.get_table_values(table_name)
        if not rows:
            print(f"Table '{table_name}' is empty.")
        for row in rows:
            print(row)

    def insert_to_table(self, table_name: str, values: dict) -> None:
        cols = ", ".join(_ident(k) for k in values)
        marks = ", ".join("?" * len(values))
        self._execute(
            f"INSERT INTO {_ident(table_name)} ({cols}) VALUES ({marks})",
            tuple(values.values()),
        )

    def insert_many(self, table_name: str, rows: Sequence[dict]) -> None:
        """One connection + one transaction for N rows (vs N of each)."""
        if not rows:
            return
        keys = list(rows[0])
        cols = ", ".join(_ident(k) for k in keys)
        marks = ", ".join("?" * len(keys))
        with self._connection() as conn:
            conn.executemany(
                f"INSERT INTO {_ident(table_name)} ({cols}) VALUES ({marks})",
                [tuple(r[k] for k in keys) for r in rows],
            )

    def delete_from_table(self, table_name: str, conditions: dict) -> None:
        if not conditions:
            return
        where = " AND ".join(f"{_ident(k)} = ?" for k in conditions)
        self._execute(
            f"DELETE FROM {_ident(table_name)} WHERE {where}", tuple(conditions.values())
        )

    def clear_table(self, table_name: str) -> None:
        self._execute(f"DELETE FROM {_ident(table_name)}")

    def delete_table(self, table_name: str) -> None:
        self._execute(f"DROP TABLE IF EXISTS {_ident(table_name)}")

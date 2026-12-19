from __future__ import annotations

import sqlite3

class EasySQL:
    def __init__(self, database_name: str):
        self.database_name = f"{database_name}.db"

    def _connection(self):
        return sqlite3.connect(self.database_name)

    def _execute(self, query: str, parameters: tuple, fetch: bool):
        with self._connection() as connection:
            cursor = connection.cursor()
            cursor.execute(query, parameters)
            return cursor.fetchall() if fetch else None

    def create_table(self, table: Table):
        query = f"CREATE TABLE IF NOT EXISTS {table.table_name} ("
        for column in table.table_columns:
            query += f"{column} {table.table_columns[column]}, "
        query = query[:-2]
        query += ")"
        result = self._execute(query, (), False)
        print(result)

    def drop_table(self, table_name: str):
        query = f"DROP TABLE IF EXISTS {table_name}"
        result = self._execute(query, (), True)
        print(result)

    def clear_table(self, table_name: str):
        query = f"DELETE FROM {table_name}"
        result = self._execute(query, (), True)
        print(result)

class Table:
    def __init__(self, table_name: str):
        self.table_name = table_name
        self.table_columns = {}

    def add_column(self, column_name: str, column_type: str):
        self.table_columns[column_name] = column_type

class InsertBuilder:
    def __init__(self, table: Table):
        self.table = table
        self.columns = {}

    def add_column(self, column_name: str, column_value: str):
        self.columns[column_name] = column_value

    def get_query(self):
        query = f"INSERT INTO {self.table.table_name} ("
        for column in self.columns:
            query += f"{column}, "
        query = query[:-2]
        query += ") VALUES ("
        for column in self.columns:
            query += f"{self.columns[column]}, "
        query = query[:-2]
        query += ")"
        print(query)
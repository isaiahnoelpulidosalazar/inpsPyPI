# inpsPyPI

`inpsPyPI` is a multipurpose Python utility library providing database wrappers, Excel automation tools, custom data structures, classical cryptography ciphers, sorting algorithms, type converters, and validation helpers.

---

## Installation

```bash
pip install inpsPyPI            # core library (no third-party dependencies)
```

Top-level imports are lazy, so `import inpsPyPI` is nearly free; modules load on first use.

---

## Table of Contents
- [EasySQL](#easysql)

---

## EasySQL

```python
from inpsPyPI import EasySQL, Table, InsertBuilder, WhereBuilder

easySql = EasySQL("sample_db") # create database

table = Table("sample_table") # create table
table.add_column("sample_column_1", "NULL")
table.add_column("sample_column_2", "INTEGER")
table.add_column("sample_column_3", "REAL")
table.add_column("sample_column_4", "TEXT")

easySql.create_table(table) # create table in the database

insert = InsertBuilder(table) # create sql insert command builder
insert.add_column("sample_column_2", "10")
insert.add_column("sample_column_3", "5.7")
insert.add_column("sample_column_4", "asdasd")

easySql.insert_to_table(insert) # run insert command from builder

easySql.get_table_values("sample_table") # get all rows in table

where = WhereBuilder(table) # create sql where query builder
where.add_column("sample_column_2", "10")
where.add_column("sample_column_3", "5.7")
where.add_column("sample_column_4", "asdasd")

easySql.delete_from_table(where) # run delete command with where query builder

easySql.get_table_values("sample_table") # get all rows in table

easySql.drop_table("sample_table") # drop table
```
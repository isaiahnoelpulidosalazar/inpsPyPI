import io
import os
import sqlite3
import tempfile
import unittest
from contextlib import redirect_stdout

import openpyxl

from inpsPyPI.builder_for_flask_jsonify import JSON_RESPONSE_TITLE, bake
from inpsPyPI.check import Check, EmailDomainValidator
from inpsPyPI.cipher import Cipher
from inpsPyPI.convert import Convert
from inpsPyPI.dictionarily import Dictionarily
from inpsPyPI.easy_sql import EasySQL
from inpsPyPI.excellent_reader import (
    get_first_column_from_all_sheets,
    get_first_column_from_sheet_index,
    get_n_column_from_all_sheets,
    get_n_column_from_sheet_index,
    set_first_column_from_all_sheets,
    set_first_column_from_sheet_index,
    set_n_column_from_all_sheets,
    set_n_column_from_sheet_index,
)
from inpsPyPI.memory import Memory
from inpsPyPI.simple_file_handler import SimpleFileHandler
from inpsPyPI.sort import (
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
from inpsPyPI.stackily import Stackily


class TempDirTestCase(unittest.TestCase):
    """Gives each test an isolated temp directory (no stray files, no PermissionError dance)."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = tmp.name

    def path(self, name):
        return os.path.join(self.tmp, name)


class TestBuilderForFlaskJsonify(unittest.TestCase):
    def test_bake_string(self):
        self.assertEqual(bake("Hello World"), {JSON_RESPONSE_TITLE: "Hello World"})

    def test_bake_dict(self):
        data = {"status": "success", "code": 200}
        self.assertEqual(bake(data), {JSON_RESPONSE_TITLE: data})

    def test_bake_integer(self):
        self.assertEqual(bake(12345), {JSON_RESPONSE_TITLE: 12345})


class TestCheck(unittest.TestCase):
    def setUp(self):
        Check.Email.reset()

    def test_email_partial_domain_validation(self):
        Check.Email.add_valid_domain_name("gmail")
        Check.Email.add_valid_domain_extension("com")
        Check.Email.should_use_full_domain(False)

        self.assertTrue(Check.Email.is_valid("user@gmail.com"))
        self.assertFalse(Check.Email.is_valid("user@yahoo.com"))
        self.assertFalse(Check.Email.is_valid("user@gmail"))
        self.assertFalse(Check.Email.is_valid("invalid_email"))

    def test_email_full_domain_validation(self):
        Check.Email.add_valid_domain("yahoo.com")
        Check.Email.should_use_full_domain(True)

        self.assertTrue(Check.Email.is_valid("user@yahoo.com"))
        self.assertFalse(Check.Email.is_valid("user@gmail.com"))
        self.assertFalse(Check.Email.is_valid("user@yahoo.org"))
        self.assertFalse(Check.Email.is_valid("invalid_email"))

    def test_email_validator_instances_are_independent(self):
        a = EmailDomainValidator(names=["gmail"], extensions=["com"])
        b = EmailDomainValidator(names=["yahoo"], extensions=["com"])
        self.assertTrue(a.is_valid("x@gmail.com"))
        self.assertFalse(b.is_valid("x@gmail.com"))

    def test_email_validator_case_tld_and_last_at(self):
        v = EmailDomainValidator(names=["company"], extensions=["uk"])
        self.assertTrue(v.is_valid("User@Company.co.uk"))
        self.assertFalse(v.is_valid("a@b@company.org"))
        self.assertFalse(v.is_valid("user@"))

    def test_is_a_valid_philippine_mobile_number(self):
        self.assertTrue(Check.is_a_valid_philippine_mobile_number("09171234567"))
        self.assertTrue(Check.is_a_valid_philippine_mobile_number("+639171234567"))
        self.assertTrue(Check.is_a_valid_philippine_mobile_number("639171234567"))
        self.assertTrue(Check.is_a_valid_philippine_mobile_number(" (0917) 123-4567 "))

        self.assertFalse(Check.is_a_valid_philippine_mobile_number("08171234567"))
        self.assertFalse(Check.is_a_valid_philippine_mobile_number("091712345"))
        self.assertFalse(Check.is_a_valid_philippine_mobile_number("091712345678"))
        self.assertFalse(Check.is_a_valid_philippine_mobile_number("0917abc4567"))
        # Unicode digits must not pass
        self.assertFalse(Check.is_a_valid_philippine_mobile_number("0917\u0661\u0662\u0663\u0664\u0665\u0666\u0667"))

    def test_is_all_numbers(self):
        self.assertTrue(Check.is_all_numbers("123456"))
        self.assertFalse(Check.is_all_numbers("123a45"))
        self.assertTrue(Check.is_all_numbers(""))

    def test_has_numbers(self):
        self.assertTrue(Check.has_numbers("abc1"))
        self.assertFalse(Check.has_numbers("abc"))
        self.assertFalse(Check.has_numbers(""))

    def test_has_symbols(self):
        self.assertTrue(Check.has_symbols("hello!"))
        self.assertFalse(Check.has_symbols("hello"))
        self.assertFalse(Check.has_symbols(""))

    def test_has_spaces(self):
        self.assertTrue(Check.has_spaces("hello world"))
        self.assertFalse(Check.has_spaces("helloworld"))
        self.assertFalse(Check.has_spaces(""))


class TestCipher(unittest.TestCase):
    def test_transposition_cipher(self):
        self.assertEqual(Cipher.transposition_cipher("HELLO WORLD"), "HLOOLELWRD")
        self.assertEqual(Cipher.transposition_cipher("1234"), "1324")

    def test_giovanni_cipher(self):
        self.assertEqual(Cipher.giovanni_cipher("HELLO WORLD", "KEYWORD", "C"), "RYCCH SHLCE")
        self.assertEqual(Cipher.giovanni_cipher("HELLO, WORLD!", "KEYWORD", "C"), "RYCCH, SHLCE!")

    def test_keyword_cipher(self):
        self.assertEqual(Cipher.keyword_cipher("HELLO WORLD", "KEYWORD"), "AOGGJ UJNGW")
        self.assertEqual(Cipher.keyword_cipher("HELLO, WORLD!", "KEYWORD"), "AOGGJ, UJNGW!")

    def test_keyword_with_non_letters_is_ignored(self):
        self.assertEqual(
            Cipher.keyword_cipher("HELLO", "KEY WORD 123"), Cipher.keyword_cipher("HELLO", "KEYWORD")
        )

    def test_caesar_cipher(self):
        self.assertEqual(Cipher.caesar_cipher("HELLO WORLD", 3), "KHOOR ZRUOG")
        self.assertEqual(Cipher.caesar_cipher("HELLO, WORLD!", 3), "KHOOR, ZRUOG!")

    def test_caesar_cipher_wraps_shift(self):
        self.assertEqual(Cipher.caesar_cipher("ABC", 29), Cipher.caesar_cipher("ABC", 3))
        self.assertEqual(Cipher.caesar_cipher("ABC", -1), "ZAB")


class TestConvert(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(Convert.reverse("python"), "nohtyp")
        self.assertEqual(Convert.reverse(""), "")

    def test_to_real_name(self):
        self.assertEqual(Convert.to_real_name("jOHN"), "John")
        self.assertEqual(Convert.to_real_name(""), "")

    def test_base64_conversions(self):
        self.assertEqual(Convert.to_base64("hello"), "aGVsbG8=")
        self.assertEqual(Convert.from_base64("aGVsbG8="), "hello")

    def test_byte_array_conversions(self):
        self.assertEqual(Convert.to_byte_array("hello"), b"hello")
        self.assertEqual(Convert.from_byte_array(b"hello"), "hello")

    def test_hex_conversions(self):
        self.assertEqual(Convert.to_hex("hello"), "68656C6C6F")
        self.assertEqual(Convert.from_hex("68656C6C6F"), "hello")

    def test_binary_conversions(self):
        bits = "0110100001100101011011000110110001101111"
        self.assertEqual(Convert.to_binary("hello"), bits)
        self.assertEqual(Convert.from_binary(bits), "hello")

    def test_non_ascii_round_trip(self):
        text = "héllo \u4e16\u754c \U0001F600"
        self.assertEqual(Convert.from_hex(Convert.to_hex(text)), text)
        self.assertEqual(Convert.from_binary(Convert.to_binary(text)), text)

    def test_numeric_conversions(self):
        self.assertEqual(Convert.to_int("100"), 100)
        self.assertEqual(Convert.to_double("3.14"), 3.14)
        self.assertEqual(Convert.to_long("100000"), 100000)
        self.assertEqual(Convert.to_float("3.14"), 3.14)


class TestDictionarily(unittest.TestCase):
    def test_add_and_show(self):
        d = Dictionarily()
        d.add("key1", "value1")
        self.assertEqual(d.show(), {"key1": "value1"})

    def test_sort(self):
        d = Dictionarily()
        d.add("b", 2)
        d.add("a", 1)
        d.sort()
        self.assertEqual(list(d.show().keys()), ["a", "b"])

    def test_sort_numbers_first(self):
        d = Dictionarily()
        d.add("b", 2)
        d.add("a", 1)
        d.add(2, "two")
        d.add(1, "one")
        d.sort_numbers_first()
        self.assertEqual(list(d.show().keys()), [1, 2, "a", "b"])


class TestEasySQL(TempDirTestCase):
    def setUp(self):
        super().setUp()
        self.sql = EasySQL(self.path("test_database"))

    def test_database_crud_operations(self):
        self.sql.create_table("users", {"id": "INTEGER PRIMARY KEY", "name": "TEXT"})

        self.sql.insert_to_table("users", {"id": 1, "name": "Alice"})
        self.sql.insert_to_table("users", {"id": 2, "name": "Bob"})

        rows = self.sql.get_table_values("users")
        self.assertEqual(rows, [(1, "Alice"), (2, "Bob")])

        self.sql.delete_from_table("users", {"id": 1})
        self.assertEqual(self.sql.get_table_values("users"), [(2, "Bob")])

        self.sql.clear_table("users")
        self.assertEqual(self.sql.get_table_values("users"), [])

        self.sql.delete_table("users")
        with self.assertRaises(sqlite3.OperationalError):
            self.sql.get_table_values("users")

    def test_insert_many(self):
        self.sql.create_table("t", {"id": "INTEGER", "v": "TEXT"})
        self.sql.insert_many("t", [{"id": i, "v": str(i)} for i in range(100)])
        self.assertEqual(len(self.sql.get_table_values("t")), 100)

    def test_identifier_injection_is_rejected(self):
        with self.assertRaises(ValueError):
            self.sql.create_table("users; DROP TABLE x", {"id": "INTEGER"})
        self.sql.create_table("users", {"id": "INTEGER"})
        with self.assertRaises(ValueError):
            self.sql.insert_to_table("users", {"id) VALUES (1); --": 1})
        with self.assertRaises(ValueError):
            self.sql.create_table("t2", {"id": "INTEGER); DROP TABLE users; --"})

    def test_print_table(self):
        self.sql.create_table("users", {"id": "INTEGER PRIMARY KEY", "name": "TEXT"})

        empty = io.StringIO()
        with redirect_stdout(empty):
            self.sql.print_table("users")
        self.assertIn("Table 'users' is empty.", empty.getvalue())

        self.sql.insert_to_table("users", {"id": 1, "name": "Alice"})
        populated = io.StringIO()
        with redirect_stdout(populated):
            self.sql.print_table("users")
        self.assertIn("(1, 'Alice')", populated.getvalue())


class TestExcellentReader(TempDirTestCase):
    def setUp(self):
        super().setUp()
        self.filename = self.path("test_sheet.xlsx")
        wb = openpyxl.Workbook()
        ws1 = wb.active
        ws1.title = "SheetA"
        ws2 = wb.create_sheet("SheetB")
        for v in ("Header1", "Header2", "ValA3", "ValA4"):
            ws1.append([v])
        for v in ("HeaderX", "HeaderY", "ValB3", "ValB4"):
            ws2.append([v])
        wb.save(self.filename)
        wb.close()

    def test_get_first_column_from_sheet_index(self):
        self.assertEqual(
            get_first_column_from_sheet_index(self.filename, 0, skip_rows=2),
            {"SHEETA": ["VALA3", "VALA4"]},
        )

    def test_get_first_column_from_all_sheets(self):
        self.assertEqual(
            get_first_column_from_all_sheets(self.filename, skip_rows=2),
            {"SHEETA": ["VALA3", "VALA4"], "SHEETB": ["VALB3", "VALB4"]},
        )

    def test_get_n_column_from_sheet_index(self):
        self.assertEqual(
            get_n_column_from_sheet_index(self.filename, 0, "A", skip_rows=2),
            {"SHEETA": ["VALA3", "VALA4"]},
        )

    def test_get_n_column_from_all_sheets(self):
        self.assertEqual(
            get_n_column_from_all_sheets(self.filename, 1, skip_rows=2),
            {"SHEETA": ["VALA3", "VALA4"], "SHEETB": ["VALB3", "VALB4"]},
        )

    def test_set_n_column_from_sheet_index_list(self):
        self.assertTrue(
            set_n_column_from_sheet_index(self.filename, 0, "B", ["NewB3", "NewB4"], skip_rows=2)
        )
        self.assertEqual(
            get_n_column_from_sheet_index(self.filename, 0, "B", skip_rows=2),
            {"SHEETA": ["NEWB3", "NEWB4"]},
        )

    def test_set_first_column_from_sheet_index_single_value(self):
        self.assertTrue(set_first_column_from_sheet_index(self.filename, 0, "Single", skip_rows=2))
        self.assertEqual(
            get_first_column_from_sheet_index(self.filename, 0, skip_rows=2),
            {"SHEETA": ["SINGLE", "SINGLE"]},
        )

    def test_set_first_column_from_all_sheets(self):
        self.assertTrue(set_first_column_from_all_sheets(self.filename, "AllSheets", skip_rows=2))
        self.assertEqual(
            get_first_column_from_all_sheets(self.filename, skip_rows=2),
            {"SHEETA": ["ALLSHEETS", "ALLSHEETS"], "SHEETB": ["ALLSHEETS", "ALLSHEETS"]},
        )

    def test_set_n_column_from_all_sheets(self):
        self.assertTrue(set_n_column_from_all_sheets(self.filename, "C", ["x", "y"], skip_rows=2))
        self.assertEqual(
            get_n_column_from_all_sheets(self.filename, "C", skip_rows=2),
            {"SHEETA": ["X", "Y"], "SHEETB": ["X", "Y"]},
        )

    def test_empty_cells_read_as_empty_string(self):
        set_n_column_from_sheet_index(self.filename, 0, "B", ["only"], skip_rows=2)
        self.assertEqual(
            get_n_column_from_sheet_index(self.filename, 0, "B", skip_rows=2),
            {"SHEETA": ["ONLY", ""]},
        )

    def test_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            get_first_column_from_sheet_index(self.path("nonexistent.xlsx"), 0)
        with self.assertRaises(FileNotFoundError):
            set_first_column_from_sheet_index(self.path("nonexistent.xlsx"), 0, "Val")

    def test_bad_sheet_index_raises(self):
        with self.assertRaises(IndexError):
            get_first_column_from_sheet_index(self.filename, 99)


class TestMemory(unittest.TestCase):
    def test_memory_lifecycle(self):
        m = Memory()
        self.assertEqual(m.count(), 0)

        m.add("data1")
        m.add("data2")
        self.assertEqual(m.count(), 2)
        self.assertTrue(m.contains("data1"))
        self.assertFalse(m.contains("data3"))
        self.assertEqual(m.get(0), "data1")
        self.assertEqual(m.get(1), "data2")

        m.remove("data1")
        self.assertEqual(m.count(), 1)
        self.assertFalse(m.contains("data1"))

        m.add("data3")
        self.assertEqual(m.remove_at(0), "data2")
        self.assertEqual(m.get(0), "data3")

        self.assertEqual(len(m), 1)
        self.assertIn("data3", m)
        self.assertEqual(list(m), ["data3"])

        m.clear()
        self.assertEqual(m.count(), 0)


class TestSimpleFileHandler(TempDirTestCase):
    def test_file_operations(self):
        p = self.path("temp_text_file.txt")
        SimpleFileHandler.write(p, "hello")
        self.assertTrue(os.path.exists(p))
        self.assertEqual(SimpleFileHandler.read(p), "hello")
        SimpleFileHandler.append(p, " world")
        self.assertEqual(SimpleFileHandler.read(p), "hello world")


class TestSort(unittest.TestCase):
    GENERIC = [
        bubble_sort, cocktail_shaker_sort, odd_even_sort, selection_sort, insertion_sort,
        shellsort, quicksort, merge_sort, heapsort, introsort, timsort, patience_sorting,
    ]
    INTS = [counting_sort, pigeonhole_sort, bead_sort]

    def test_generic_sorts(self):
        arr = [5, 2, 9, 1, 5, 6, -3, 0]
        for fn in self.GENERIC + [counting_sort, pigeonhole_sort]:
            with self.subTest(fn=fn.__name__):
                self.assertEqual(fn(list(arr)), sorted(arr))

    def test_edge_cases(self):
        for fn in self.GENERIC + self.INTS + [bucket_sort_uniform, bogosort]:
            with self.subTest(fn=fn.__name__):
                self.assertEqual(fn([]), [])
                self.assertEqual(fn([1] if fn is not bucket_sort_uniform else [0.5]),
                                 [1] if fn is not bucket_sort_uniform else [0.5])

    def test_does_not_mutate_input(self):
        for fn in self.GENERIC + self.INTS:
            with self.subTest(fn=fn.__name__):
                arr = [5, 2, 9, 1, 5, 6]
                original = list(arr)
                result = fn(arr)
                self.assertEqual(arr, original)
                self.assertIsNot(result, arr)

    def test_sorted_and_reversed_inputs(self):
        for fn in self.GENERIC:
            with self.subTest(fn=fn.__name__):
                self.assertEqual(fn(list(range(50))), list(range(50)))
                self.assertEqual(fn(list(range(50, 0, -1))), list(range(1, 51)))

    def test_merge_sort_is_stable(self):
        pairs = [(1, "a"), (0, "x"), (1, "b"), (0, "y")]

        class Key:
            def __init__(self, p):
                self.p = p

            def __lt__(self, other):
                return self.p[0] < other.p[0]

        result = [k.p for k in merge_sort([Key(p) for p in pairs])]
        self.assertEqual(result, [(0, "x"), (0, "y"), (1, "a"), (1, "b")])

    def test_counting_sort_handles_negatives(self):
        self.assertEqual(counting_sort([3, -1, 2, -5, 0]), [-5, -1, 0, 2, 3])

    def test_bucket_sort_uniform(self):
        arr = [0.5, 0.1, 0.9, 0.2, 0.7]
        self.assertEqual(bucket_sort_uniform(arr), sorted(arr))
        with self.assertRaises(ValueError):
            bucket_sort_uniform([0.5, 1.0])

    def test_bogosort(self):
        self.assertEqual(bogosort([2, 1]), [1, 2])

    def test_bead_sort(self):
        arr = [5, 2, 9, 1, 5, 6]
        self.assertEqual(bead_sort(list(arr)), sorted(arr))
        with self.assertRaises(ValueError):
            bead_sort([-1, 2])


class TestStackily(unittest.TestCase):
    def test_stack_operations(self):
        s = Stackily()
        self.assertTrue(s.is_empty())
        self.assertEqual(s.size(), 0)

        s.push("item1")
        s.push("item2")
        self.assertFalse(s.is_empty())
        self.assertEqual(s.size(), 2)
        self.assertEqual(s.peek(), "item2")

        self.assertEqual(s.pop(), "item2")
        self.assertEqual(s.size(), 1)
        self.assertEqual(s.peek(), "item1")
        self.assertEqual(s.to_list(), ["item1"])

    def test_empty_stack_errors_and_copy(self):
        s = Stackily()
        with self.assertRaises(IndexError):
            s.pop()
        with self.assertRaises(IndexError):
            s.peek()
        s.push(1)
        s.to_list().append(99)
        self.assertEqual(s.size(), 1)


class TestPackage(unittest.TestCase):
    def test_lazy_exports(self):
        import inpsPyPI

        self.assertIs(inpsPyPI.Memory, Memory)
        self.assertIn("quicksort", dir(inpsPyPI))
        with self.assertRaises(AttributeError):
            inpsPyPI.does_not_exist

    def test_submodule_import(self):
        from inpsPyPI import sort

        self.assertEqual(sort.quicksort([3, 1, 2]), [1, 2, 3])


if __name__ == "__main__":
    unittest.main()

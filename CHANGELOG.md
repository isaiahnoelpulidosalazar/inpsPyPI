# Changelog

## 2.0.0
- Lazy top-level imports (`import inpsPyPI` is now nearly free)
- `openpyxl` is now an optional extra: `pip install inpsPyPI[excel]`; unused `unidecode` dependency removed
- BREAKING: `excellent_reader` raises exceptions instead of printing and returning `None`/`False`; empty cells read as `""` instead of `"NONE"`
- BREAKING: sorting functions never mutate their input and always return a new list
- BREAKING: `test_method` / `test.py` removed from the public API
- `Check.Email` is now backed by the instance-based `EmailDomainValidator` (case-insensitive, real TLD matching)
- `Convert` hex/binary conversions work on UTF-8 bytes and round-trip every character
- `EasySQL` validates and quotes identifiers; new `insert_many`
- Input validation for calculators; fixed infinite loop for non-positive Collatz input
- Fixed bugs in `counting_sort`, `pigeonhole_sort`, `bucket_sort_uniform`, `introsort`, `merge_sort` (stability), ciphers (shift/keyword handling)
- `Stackily.pop()` now returns the popped item

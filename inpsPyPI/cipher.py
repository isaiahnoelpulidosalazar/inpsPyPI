from __future__ import annotations

import string

_ALPHABET = string.ascii_uppercase
_N = len(_ALPHABET)


def _keyed_alphabet(keyword: str) -> str:
    # dict.fromkeys de-duplicates while preserving order in O(n);
    # filtering to A-Z prevents an alphabet longer than 26 characters.
    letters = [c for c in keyword.upper() if c in _ALPHABET]
    return "".join(dict.fromkeys([*letters, *_ALPHABET]))


def _substitute(text: str, cipher_alphabet: str) -> str:
    # One C-level pass. Characters absent from the table (spaces, digits,
    # punctuation) pass through untouched.
    return text.upper().translate(str.maketrans(_ALPHABET, cipher_alphabet))


class Cipher:
    ALPHABET = _ALPHABET

    @staticmethod
    def transposition_cipher(text: str) -> str:
        text = text.replace(" ", "").upper()
        return text[::2] + text[1::2]

    @staticmethod
    def keyword_cipher(text: str, keyword: str) -> str:
        return _substitute(text, _keyed_alphabet(keyword))

    @staticmethod
    def giovanni_cipher(text: str, keyword: str, key_letter: str) -> str:
        alphabet = _keyed_alphabet(keyword)
        k = _ALPHABET.index(key_letter.upper()) % _N  # ValueError on a non-letter key
        rotated = alphabet[_N - k:] + alphabet[:_N - k]
        return _substitute(text, rotated)

    @staticmethod
    def caesar_cipher(text: str, shift: int) -> str:
        shift %= _N  # handles shift >= 26 and negative shifts
        return _substitute(text, _ALPHABET[shift:] + _ALPHABET[:shift])

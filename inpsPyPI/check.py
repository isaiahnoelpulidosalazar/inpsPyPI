from __future__ import annotations

import re
import socket
from collections.abc import Iterable
from string import digits as _digits, punctuation as _punctuation

# Module-level constants: built once, C-speed set operations.
_DIGITS = frozenset(_digits)
_SYMBOLS = frozenset(_punctuation)
_PH_MOBILE = re.compile(r"(?:09|\+639|639)[0-9]{9}")  # [0-9], not \d (matches Unicode digits)
_PH_NOISE = re.compile(r"[\s\-()]")


class EmailDomainValidator:
    """Instance-based email domain validator (no shared global state)."""

    def __init__(
        self,
        *,
        names: Iterable[str] = (),
        extensions: Iterable[str] = (),
        domains: Iterable[str] = (),
        use_full_domain: bool = False,
    ):
        # sets: O(1) membership; lower-cased: case-insensitive matching
        self.names = {n.lower() for n in names}
        self.extensions = {e.lower() for e in extensions}
        self.domains = {d.lower() for d in domains}
        self.use_full_domain = use_full_domain

    def add_valid_domain_name(self, s: str) -> None:
        self.names.add(s.lower())

    def add_valid_domain_extension(self, s: str) -> None:
        self.extensions.add(s.lower())

    def add_valid_domain(self, s: str) -> None:
        self.domains.add(s.lower())

    def is_valid(self, email: str) -> bool:
        # The domain is whatever follows the LAST '@'; no exceptions as control flow.
        _, at, domain = email.rpartition("@")
        domain = domain.lower()
        if not at or not domain:
            return False
        if self.use_full_domain:
            return domain in self.domains
        parts = domain.split(".")
        # Compare against the real TLD (last label): company.co.uk -> "uk"
        return len(parts) >= 2 and parts[0] in self.names and parts[-1] in self.extensions


class _LegacyEmail:
    """Backwards-compatible `Check.Email` API backed by a shared validator.

    Prefer creating your own `EmailDomainValidator` instance.
    """

    _validator = EmailDomainValidator()

    @classmethod
    def add_valid_domain_name(cls, string: str) -> None:
        cls._validator.add_valid_domain_name(string)

    @classmethod
    def add_valid_domain_extension(cls, string: str) -> None:
        cls._validator.add_valid_domain_extension(string)

    @classmethod
    def add_valid_domain(cls, string: str) -> None:
        cls._validator.add_valid_domain(string)

    @classmethod
    def should_use_full_domain(cls, boolean: bool = True) -> None:
        cls._validator.use_full_domain = boolean

    @classmethod
    def is_valid(cls, string: str) -> bool:
        return cls._validator.is_valid(string)

    @classmethod
    def reset(cls) -> None:
        """Clear all configured domains and return to partial-domain mode."""
        cls._validator = EmailDomainValidator()


class Check:
    Email = _LegacyEmail

    @staticmethod
    def is_a_valid_philippine_mobile_number(string: str) -> bool:
        return bool(_PH_MOBILE.fullmatch(_PH_NOISE.sub("", string)))

    @staticmethod
    def is_all_numbers(string: str) -> bool:
        return _DIGITS.issuperset(string)  # empty string -> True

    @staticmethod
    def has_numbers(string: str) -> bool:
        return not _DIGITS.isdisjoint(string)

    @staticmethod
    def has_symbols(string: str) -> bool:
        return not _SYMBOLS.isdisjoint(string)

    @staticmethod
    def has_spaces(string: str) -> bool:
        return " " in string

    @staticmethod
    def is_connected(host: str = "8.8.8.8", port: int = 53, timeout: float = 3.0) -> bool:
        try:
            with socket.create_connection((host, port), timeout=timeout):  # closes the socket
                return True
        except OSError:
            return False

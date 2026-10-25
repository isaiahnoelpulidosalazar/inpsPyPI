import base64


class Convert:
    @staticmethod
    def reverse(string: str) -> str:
        return string[::-1]

    @staticmethod
    def to_real_name(string: str) -> str:
        return string.capitalize()

    @staticmethod
    def to_base64(string: str) -> str:
        return base64.b64encode(string.encode("utf-8")).decode("ascii")

    @staticmethod
    def from_base64(string: str) -> str:
        return base64.b64decode(string).decode("utf-8")

    @staticmethod
    def to_byte_array(string: str) -> bytes:
        return string.encode("utf-8")

    @staticmethod
    def from_byte_array(array: bytes) -> str:
        return array.decode("utf-8")

    # Hex/binary work on UTF-8 *bytes*, so every character round-trips.
    @staticmethod
    def to_hex(string: str) -> str:
        return string.encode("utf-8").hex().upper()

    @staticmethod
    def from_hex(string: str) -> str:
        return bytes.fromhex(string).decode("utf-8")

    @staticmethod
    def to_binary(string: str) -> str:
        return "".join(f"{b:08b}" for b in string.encode("utf-8"))

    @staticmethod
    def from_binary(string: str) -> str:
        return bytes(int(string[i:i + 8], 2) for i in range(0, len(string), 8)).decode("utf-8")

    @staticmethod
    def to_int(string: str) -> int:
        return int(string)

    to_long = to_int  # aliases instead of duplicate bodies

    @staticmethod
    def to_float(string: str) -> float:
        return float(string)

    to_double = to_float

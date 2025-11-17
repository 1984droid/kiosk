from enum import Enum


class ScanTypes(str, Enum):
    BIN = "Bin"
    NONE = "None"
    PART = "Part"

    def __str__(self) -> str:
        return str(self.value)

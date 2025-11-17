from enum import Enum


class DataSetDateTime(str, Enum):
    LOCAL = "Local"
    UNSPECIFIED = "Unspecified"
    UNSPECIFIEDLOCAL = "UnspecifiedLocal"
    UTC = "Utc"

    def __str__(self) -> str:
        return str(self.value)

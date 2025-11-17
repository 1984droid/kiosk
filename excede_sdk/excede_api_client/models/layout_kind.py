from enum import Enum


class LayoutKind(str, Enum):
    AUTO = "Auto"
    EXPLICIT = "Explicit"
    SEQUENTIAL = "Sequential"

    def __str__(self) -> str:
        return str(self.value)

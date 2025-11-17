from enum import Enum


class DigitShapes(str, Enum):
    CONTEXT = "Context"
    NATIVENATIONAL = "NativeNational"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)

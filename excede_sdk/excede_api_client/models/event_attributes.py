from enum import Enum


class EventAttributes(str, Enum):
    NONE = "None"
    RTSPECIALNAME = "RTSpecialName"
    SPECIALNAME = "SpecialName"

    def __str__(self) -> str:
        return str(self.value)

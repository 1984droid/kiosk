from enum import Enum


class PropertyAttributes(str, Enum):
    HASDEFAULT = "HasDefault"
    NONE = "None"
    RESERVED2 = "Reserved2"
    RESERVED3 = "Reserved3"
    RESERVED4 = "Reserved4"
    RESERVEDMASK = "ReservedMask"
    RTSPECIALNAME = "RTSpecialName"
    SPECIALNAME = "SpecialName"

    def __str__(self) -> str:
        return str(self.value)

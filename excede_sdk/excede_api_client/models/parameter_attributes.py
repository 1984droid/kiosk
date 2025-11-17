from enum import Enum


class ParameterAttributes(str, Enum):
    HASDEFAULT = "HasDefault"
    HASFIELDMARSHAL = "HasFieldMarshal"
    IN = "In"
    LCID = "Lcid"
    NONE = "None"
    OPTIONAL = "Optional"
    OUT = "Out"
    RESERVED3 = "Reserved3"
    RESERVED4 = "Reserved4"
    RESERVEDMASK = "ReservedMask"
    RETVAL = "Retval"

    def __str__(self) -> str:
        return str(self.value)

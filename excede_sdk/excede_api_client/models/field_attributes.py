from enum import Enum


class FieldAttributes(str, Enum):
    ASSEMBLY = "Assembly"
    FAMANDASSEM = "FamANDAssem"
    FAMILY = "Family"
    FAMORASSEM = "FamORAssem"
    FIELDACCESSMASK = "FieldAccessMask"
    HASDEFAULT = "HasDefault"
    HASFIELDMARSHAL = "HasFieldMarshal"
    HASFIELDRVA = "HasFieldRVA"
    INITONLY = "InitOnly"
    LITERAL = "Literal"
    NOTSERIALIZED = "NotSerialized"
    PINVOKEIMPL = "PinvokeImpl"
    PRIVATE = "Private"
    PRIVATESCOPE = "PrivateScope"
    PUBLIC = "Public"
    RESERVEDMASK = "ReservedMask"
    RTSPECIALNAME = "RTSpecialName"
    SPECIALNAME = "SpecialName"
    STATIC = "Static"

    def __str__(self) -> str:
        return str(self.value)

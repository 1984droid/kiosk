from enum import Enum


class MethodAttributes(str, Enum):
    ABSTRACT = "Abstract"
    ASSEMBLY = "Assembly"
    CHECKACCESSONOVERRIDE = "CheckAccessOnOverride"
    FAMANDASSEM = "FamANDAssem"
    FAMILY = "Family"
    FAMORASSEM = "FamORAssem"
    FINAL = "Final"
    HASSECURITY = "HasSecurity"
    HIDEBYSIG = "HideBySig"
    MEMBERACCESSMASK = "MemberAccessMask"
    NEWSLOT = "NewSlot"
    PINVOKEIMPL = "PinvokeImpl"
    PRIVATE = "Private"
    PRIVATESCOPE = "PrivateScope"
    PUBLIC = "Public"
    REQUIRESECOBJECT = "RequireSecObject"
    RESERVEDMASK = "ReservedMask"
    RTSPECIALNAME = "RTSpecialName"
    SPECIALNAME = "SpecialName"
    STATIC = "Static"
    UNMANAGEDEXPORT = "UnmanagedExport"
    VIRTUAL = "Virtual"

    def __str__(self) -> str:
        return str(self.value)

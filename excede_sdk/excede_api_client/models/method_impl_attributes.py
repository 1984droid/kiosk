from enum import Enum


class MethodImplAttributes(str, Enum):
    AGGRESSIVEINLINING = "AggressiveInlining"
    AGGRESSIVEOPTIMIZATION = "AggressiveOptimization"
    CODETYPEMASK = "CodeTypeMask"
    FORWARDREF = "ForwardRef"
    IL = "IL"
    INTERNALCALL = "InternalCall"
    MANAGEDMASK = "ManagedMask"
    MAXMETHODIMPLVAL = "MaxMethodImplVal"
    NATIVE = "Native"
    NOINLINING = "NoInlining"
    NOOPTIMIZATION = "NoOptimization"
    OPTIL = "OPTIL"
    PRESERVESIG = "PreserveSig"
    SYNCHRONIZED = "Synchronized"

    def __str__(self) -> str:
        return str(self.value)

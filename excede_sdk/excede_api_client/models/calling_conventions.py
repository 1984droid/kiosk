from enum import Enum


class CallingConventions(str, Enum):
    ANY = "Any"
    EXPLICITTHIS = "ExplicitThis"
    HASTHIS = "HasThis"
    STANDARD = "Standard"
    VARARGS = "VarArgs"

    def __str__(self) -> str:
        return str(self.value)

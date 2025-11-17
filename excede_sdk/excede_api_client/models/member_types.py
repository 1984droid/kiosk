from enum import Enum


class MemberTypes(str, Enum):
    ALL = "All"
    CONSTRUCTOR = "Constructor"
    CUSTOM = "Custom"
    EVENT = "Event"
    FIELD = "Field"
    METHOD = "Method"
    NESTEDTYPE = "NestedType"
    PROPERTY = "Property"
    TYPEINFO = "TypeInfo"

    def __str__(self) -> str:
        return str(self.value)

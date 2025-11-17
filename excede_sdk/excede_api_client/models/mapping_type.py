from enum import Enum


class MappingType(str, Enum):
    ATTRIBUTE = "Attribute"
    ELEMENT = "Element"
    HIDDEN = "Hidden"
    SIMPLECONTENT = "SimpleContent"

    def __str__(self) -> str:
        return str(self.value)

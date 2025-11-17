from enum import Enum


class SerializationFormat(str, Enum):
    BINARY = "Binary"
    XML = "Xml"

    def __str__(self) -> str:
        return str(self.value)

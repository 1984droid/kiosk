from enum import Enum


class SchemaSerializationMode(str, Enum):
    EXCLUDESCHEMA = "ExcludeSchema"
    INCLUDESCHEMA = "IncludeSchema"

    def __str__(self) -> str:
        return str(self.value)

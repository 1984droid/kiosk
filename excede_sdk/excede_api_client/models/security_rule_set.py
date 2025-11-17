from enum import Enum


class SecurityRuleSet(str, Enum):
    LEVEL1 = "Level1"
    LEVEL2 = "Level2"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)

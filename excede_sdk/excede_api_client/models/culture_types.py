from enum import Enum


class CultureTypes(str, Enum):
    ALLCULTURES = "AllCultures"
    FRAMEWORKCULTURES = "FrameworkCultures"
    INSTALLEDWIN32CULTURES = "InstalledWin32Cultures"
    NEUTRALCULTURES = "NeutralCultures"
    REPLACEMENTCULTURES = "ReplacementCultures"
    SPECIFICCULTURES = "SpecificCultures"
    USERCUSTOMCULTURE = "UserCustomCulture"
    WINDOWSONLYCULTURES = "WindowsOnlyCultures"

    def __str__(self) -> str:
        return str(self.value)

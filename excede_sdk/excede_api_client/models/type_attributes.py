from enum import Enum


class TypeAttributes(str, Enum):
    ABSTRACT = "Abstract"
    AUTOCLASS = "AutoClass"
    BEFOREFIELDINIT = "BeforeFieldInit"
    CUSTOMFORMATMASK = "CustomFormatMask"
    EXPLICITLAYOUT = "ExplicitLayout"
    HASSECURITY = "HasSecurity"
    IMPORT = "Import"
    INTERFACE = "Interface"
    LAYOUTMASK = "LayoutMask"
    NESTEDASSEMBLY = "NestedAssembly"
    NESTEDFAMANDASSEM = "NestedFamANDAssem"
    NESTEDFAMILY = "NestedFamily"
    NESTEDPRIVATE = "NestedPrivate"
    NESTEDPUBLIC = "NestedPublic"
    NOTPUBLIC = "NotPublic"
    PUBLIC = "Public"
    RESERVEDMASK = "ReservedMask"
    RTSPECIALNAME = "RTSpecialName"
    SEALED = "Sealed"
    SEQUENTIALLAYOUT = "SequentialLayout"
    SERIALIZABLE = "Serializable"
    SPECIALNAME = "SpecialName"
    STRINGFORMATMASK = "StringFormatMask"
    UNICODECLASS = "UnicodeClass"
    VISIBILITYMASK = "VisibilityMask"
    WINDOWSRUNTIME = "WindowsRuntime"

    def __str__(self) -> str:
        return str(self.value)

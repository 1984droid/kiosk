from enum import Enum


class GenericParameterAttributes(str, Enum):
    CONTRAVARIANT = "Contravariant"
    COVARIANT = "Covariant"
    DEFAULTCONSTRUCTORCONSTRAINT = "DefaultConstructorConstraint"
    NONE = "None"
    NOTNULLABLEVALUETYPECONSTRAINT = "NotNullableValueTypeConstraint"
    REFERENCETYPECONSTRAINT = "ReferenceTypeConstraint"
    SPECIALCONSTRAINTMASK = "SpecialConstraintMask"
    VARIANCEMASK = "VarianceMask"

    def __str__(self) -> str:
        return str(self.value)

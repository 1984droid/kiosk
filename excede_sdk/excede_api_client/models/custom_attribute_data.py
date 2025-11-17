from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.constructor_info import ConstructorInfo
    from ..models.custom_attribute_named_argument import CustomAttributeNamedArgument
    from ..models.custom_attribute_typed_argument import CustomAttributeTypedArgument
    from ..models.type_ import Type


T = TypeVar("T", bound="CustomAttributeData")


@_attrs_define
class CustomAttributeData:
    attribute_type: Type | Unset = UNSET
    constructor: ConstructorInfo | Unset = UNSET
    constructor_arguments: list[CustomAttributeTypedArgument] | None | Unset = UNSET
    named_arguments: list[CustomAttributeNamedArgument] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        attribute_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attribute_type, Unset):
            attribute_type = self.attribute_type.to_dict()

        constructor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.constructor, Unset):
            constructor = self.constructor.to_dict()

        constructor_arguments: list[dict[str, Any]] | None | Unset
        if isinstance(self.constructor_arguments, Unset):
            constructor_arguments = UNSET
        elif isinstance(self.constructor_arguments, list):
            constructor_arguments = []
            for constructor_arguments_type_0_item_data in self.constructor_arguments:
                constructor_arguments_type_0_item = constructor_arguments_type_0_item_data.to_dict()
                constructor_arguments.append(constructor_arguments_type_0_item)

        else:
            constructor_arguments = self.constructor_arguments

        named_arguments: list[dict[str, Any]] | None | Unset
        if isinstance(self.named_arguments, Unset):
            named_arguments = UNSET
        elif isinstance(self.named_arguments, list):
            named_arguments = []
            for named_arguments_type_0_item_data in self.named_arguments:
                named_arguments_type_0_item = named_arguments_type_0_item_data.to_dict()
                named_arguments.append(named_arguments_type_0_item)

        else:
            named_arguments = self.named_arguments

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if attribute_type is not UNSET:
            field_dict["AttributeType"] = attribute_type
        if constructor is not UNSET:
            field_dict["Constructor"] = constructor
        if constructor_arguments is not UNSET:
            field_dict["ConstructorArguments"] = constructor_arguments
        if named_arguments is not UNSET:
            field_dict["NamedArguments"] = named_arguments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.constructor_info import ConstructorInfo
        from ..models.custom_attribute_named_argument import CustomAttributeNamedArgument
        from ..models.custom_attribute_typed_argument import CustomAttributeTypedArgument
        from ..models.type_ import Type

        d = dict(src_dict)
        _attribute_type = d.pop("AttributeType", UNSET)
        attribute_type: Type | Unset
        if isinstance(_attribute_type, Unset):
            attribute_type = UNSET
        else:
            attribute_type = Type.from_dict(_attribute_type)

        _constructor = d.pop("Constructor", UNSET)
        constructor: ConstructorInfo | Unset
        if isinstance(_constructor, Unset):
            constructor = UNSET
        else:
            constructor = ConstructorInfo.from_dict(_constructor)

        def _parse_constructor_arguments(data: object) -> list[CustomAttributeTypedArgument] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                constructor_arguments_type_0 = []
                _constructor_arguments_type_0 = data
                for constructor_arguments_type_0_item_data in _constructor_arguments_type_0:
                    constructor_arguments_type_0_item = CustomAttributeTypedArgument.from_dict(
                        constructor_arguments_type_0_item_data
                    )

                    constructor_arguments_type_0.append(constructor_arguments_type_0_item)

                return constructor_arguments_type_0
            except:  # noqa: E722
                pass
            return cast(list[CustomAttributeTypedArgument] | None | Unset, data)

        constructor_arguments = _parse_constructor_arguments(d.pop("ConstructorArguments", UNSET))

        def _parse_named_arguments(data: object) -> list[CustomAttributeNamedArgument] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                named_arguments_type_0 = []
                _named_arguments_type_0 = data
                for named_arguments_type_0_item_data in _named_arguments_type_0:
                    named_arguments_type_0_item = CustomAttributeNamedArgument.from_dict(
                        named_arguments_type_0_item_data
                    )

                    named_arguments_type_0.append(named_arguments_type_0_item)

                return named_arguments_type_0
            except:  # noqa: E722
                pass
            return cast(list[CustomAttributeNamedArgument] | None | Unset, data)

        named_arguments = _parse_named_arguments(d.pop("NamedArguments", UNSET))

        custom_attribute_data = cls(
            attribute_type=attribute_type,
            constructor=constructor,
            constructor_arguments=constructor_arguments,
            named_arguments=named_arguments,
        )

        return custom_attribute_data

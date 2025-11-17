from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.type_ import Type


T = TypeVar("T", bound="CustomAttributeTypedArgument")


@_attrs_define
class CustomAttributeTypedArgument:
    argument_type: Type | Unset = UNSET
    value: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        argument_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.argument_type, Unset):
            argument_type = self.argument_type.to_dict()

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if argument_type is not UNSET:
            field_dict["ArgumentType"] = argument_type
        if value is not UNSET:
            field_dict["Value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.type_ import Type

        d = dict(src_dict)
        _argument_type = d.pop("ArgumentType", UNSET)
        argument_type: Type | Unset
        if isinstance(_argument_type, Unset):
            argument_type = UNSET
        else:
            argument_type = Type.from_dict(_argument_type)

        value = d.pop("Value", UNSET)

        custom_attribute_typed_argument = cls(
            argument_type=argument_type,
            value=value,
        )

        return custom_attribute_typed_argument

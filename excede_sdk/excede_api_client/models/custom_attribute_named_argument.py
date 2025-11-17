from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_attribute_typed_argument import CustomAttributeTypedArgument
    from ..models.member_info import MemberInfo


T = TypeVar("T", bound="CustomAttributeNamedArgument")


@_attrs_define
class CustomAttributeNamedArgument:
    member_info: MemberInfo | Unset = UNSET
    typed_value: CustomAttributeTypedArgument | Unset = UNSET
    member_name: None | str | Unset = UNSET
    is_field: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        member_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.member_info, Unset):
            member_info = self.member_info.to_dict()

        typed_value: dict[str, Any] | Unset = UNSET
        if not isinstance(self.typed_value, Unset):
            typed_value = self.typed_value.to_dict()

        member_name: None | str | Unset
        if isinstance(self.member_name, Unset):
            member_name = UNSET
        else:
            member_name = self.member_name

        is_field = self.is_field

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if member_info is not UNSET:
            field_dict["MemberInfo"] = member_info
        if typed_value is not UNSET:
            field_dict["TypedValue"] = typed_value
        if member_name is not UNSET:
            field_dict["MemberName"] = member_name
        if is_field is not UNSET:
            field_dict["IsField"] = is_field

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_attribute_typed_argument import CustomAttributeTypedArgument
        from ..models.member_info import MemberInfo

        d = dict(src_dict)
        _member_info = d.pop("MemberInfo", UNSET)
        member_info: MemberInfo | Unset
        if isinstance(_member_info, Unset):
            member_info = UNSET
        else:
            member_info = MemberInfo.from_dict(_member_info)

        _typed_value = d.pop("TypedValue", UNSET)
        typed_value: CustomAttributeTypedArgument | Unset
        if isinstance(_typed_value, Unset):
            typed_value = UNSET
        else:
            typed_value = CustomAttributeTypedArgument.from_dict(_typed_value)

        def _parse_member_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_name = _parse_member_name(d.pop("MemberName", UNSET))

        is_field = d.pop("IsField", UNSET)

        custom_attribute_named_argument = cls(
            member_info=member_info,
            typed_value=typed_value,
            member_name=member_name,
            is_field=is_field,
        )

        return custom_attribute_named_argument

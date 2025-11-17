from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.parameter_attributes import ParameterAttributes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_attribute_data import CustomAttributeData
    from ..models.member_info import MemberInfo
    from ..models.type_ import Type


T = TypeVar("T", bound="ParameterInfo")


@_attrs_define
class ParameterInfo:
    attributes: ParameterAttributes | Unset = UNSET
    member: MemberInfo | Unset = UNSET
    name: None | str | Unset = UNSET
    parameter_type: Type | Unset = UNSET
    position: int | Unset = UNSET
    is_in: bool | Unset = UNSET
    is_lcid: bool | Unset = UNSET
    is_optional: bool | Unset = UNSET
    is_out: bool | Unset = UNSET
    is_retval: bool | Unset = UNSET
    default_value: Any | Unset = UNSET
    raw_default_value: Any | Unset = UNSET
    has_default_value: bool | Unset = UNSET
    custom_attributes: list[CustomAttributeData] | None | Unset = UNSET
    metadata_token: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        attributes: str | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.value

        member: dict[str, Any] | Unset = UNSET
        if not isinstance(self.member, Unset):
            member = self.member.to_dict()

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        parameter_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameter_type, Unset):
            parameter_type = self.parameter_type.to_dict()

        position = self.position

        is_in = self.is_in

        is_lcid = self.is_lcid

        is_optional = self.is_optional

        is_out = self.is_out

        is_retval = self.is_retval

        default_value = self.default_value

        raw_default_value = self.raw_default_value

        has_default_value = self.has_default_value

        custom_attributes: list[dict[str, Any]] | None | Unset
        if isinstance(self.custom_attributes, Unset):
            custom_attributes = UNSET
        elif isinstance(self.custom_attributes, list):
            custom_attributes = []
            for custom_attributes_type_0_item_data in self.custom_attributes:
                custom_attributes_type_0_item = custom_attributes_type_0_item_data.to_dict()
                custom_attributes.append(custom_attributes_type_0_item)

        else:
            custom_attributes = self.custom_attributes

        metadata_token = self.metadata_token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if attributes is not UNSET:
            field_dict["Attributes"] = attributes
        if member is not UNSET:
            field_dict["Member"] = member
        if name is not UNSET:
            field_dict["Name"] = name
        if parameter_type is not UNSET:
            field_dict["ParameterType"] = parameter_type
        if position is not UNSET:
            field_dict["Position"] = position
        if is_in is not UNSET:
            field_dict["IsIn"] = is_in
        if is_lcid is not UNSET:
            field_dict["IsLcid"] = is_lcid
        if is_optional is not UNSET:
            field_dict["IsOptional"] = is_optional
        if is_out is not UNSET:
            field_dict["IsOut"] = is_out
        if is_retval is not UNSET:
            field_dict["IsRetval"] = is_retval
        if default_value is not UNSET:
            field_dict["DefaultValue"] = default_value
        if raw_default_value is not UNSET:
            field_dict["RawDefaultValue"] = raw_default_value
        if has_default_value is not UNSET:
            field_dict["HasDefaultValue"] = has_default_value
        if custom_attributes is not UNSET:
            field_dict["CustomAttributes"] = custom_attributes
        if metadata_token is not UNSET:
            field_dict["MetadataToken"] = metadata_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_attribute_data import CustomAttributeData
        from ..models.member_info import MemberInfo
        from ..models.type_ import Type

        d = dict(src_dict)
        _attributes = d.pop("Attributes", UNSET)
        attributes: ParameterAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = ParameterAttributes(_attributes)

        _member = d.pop("Member", UNSET)
        member: MemberInfo | Unset
        if isinstance(_member, Unset):
            member = UNSET
        else:
            member = MemberInfo.from_dict(_member)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        _parameter_type = d.pop("ParameterType", UNSET)
        parameter_type: Type | Unset
        if isinstance(_parameter_type, Unset):
            parameter_type = UNSET
        else:
            parameter_type = Type.from_dict(_parameter_type)

        position = d.pop("Position", UNSET)

        is_in = d.pop("IsIn", UNSET)

        is_lcid = d.pop("IsLcid", UNSET)

        is_optional = d.pop("IsOptional", UNSET)

        is_out = d.pop("IsOut", UNSET)

        is_retval = d.pop("IsRetval", UNSET)

        default_value = d.pop("DefaultValue", UNSET)

        raw_default_value = d.pop("RawDefaultValue", UNSET)

        has_default_value = d.pop("HasDefaultValue", UNSET)

        def _parse_custom_attributes(data: object) -> list[CustomAttributeData] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                custom_attributes_type_0 = []
                _custom_attributes_type_0 = data
                for custom_attributes_type_0_item_data in _custom_attributes_type_0:
                    custom_attributes_type_0_item = CustomAttributeData.from_dict(custom_attributes_type_0_item_data)

                    custom_attributes_type_0.append(custom_attributes_type_0_item)

                return custom_attributes_type_0
            except:  # noqa: E722
                pass
            return cast(list[CustomAttributeData] | None | Unset, data)

        custom_attributes = _parse_custom_attributes(d.pop("CustomAttributes", UNSET))

        metadata_token = d.pop("MetadataToken", UNSET)

        parameter_info = cls(
            attributes=attributes,
            member=member,
            name=name,
            parameter_type=parameter_type,
            position=position,
            is_in=is_in,
            is_lcid=is_lcid,
            is_optional=is_optional,
            is_out=is_out,
            is_retval=is_retval,
            default_value=default_value,
            raw_default_value=raw_default_value,
            has_default_value=has_default_value,
            custom_attributes=custom_attributes,
            metadata_token=metadata_token,
        )

        return parameter_info

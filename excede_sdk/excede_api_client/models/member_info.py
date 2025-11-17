from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.member_types import MemberTypes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_attribute_data import CustomAttributeData
    from ..models.module import Module
    from ..models.type_ import Type


T = TypeVar("T", bound="MemberInfo")


@_attrs_define
class MemberInfo:
    member_type: MemberTypes | Unset = UNSET
    name: None | str | Unset = UNSET
    declaring_type: Type | Unset = UNSET
    reflected_type: Type | Unset = UNSET
    module: Module | Unset = UNSET
    custom_attributes: list[CustomAttributeData] | None | Unset = UNSET
    is_collectible: bool | Unset = UNSET
    metadata_token: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        member_type: str | Unset = UNSET
        if not isinstance(self.member_type, Unset):
            member_type = self.member_type.value

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        declaring_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.declaring_type, Unset):
            declaring_type = self.declaring_type.to_dict()

        reflected_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reflected_type, Unset):
            reflected_type = self.reflected_type.to_dict()

        module: dict[str, Any] | Unset = UNSET
        if not isinstance(self.module, Unset):
            module = self.module.to_dict()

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

        is_collectible = self.is_collectible

        metadata_token = self.metadata_token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if member_type is not UNSET:
            field_dict["MemberType"] = member_type
        if name is not UNSET:
            field_dict["Name"] = name
        if declaring_type is not UNSET:
            field_dict["DeclaringType"] = declaring_type
        if reflected_type is not UNSET:
            field_dict["ReflectedType"] = reflected_type
        if module is not UNSET:
            field_dict["Module"] = module
        if custom_attributes is not UNSET:
            field_dict["CustomAttributes"] = custom_attributes
        if is_collectible is not UNSET:
            field_dict["IsCollectible"] = is_collectible
        if metadata_token is not UNSET:
            field_dict["MetadataToken"] = metadata_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_attribute_data import CustomAttributeData
        from ..models.module import Module
        from ..models.type_ import Type

        d = dict(src_dict)
        _member_type = d.pop("MemberType", UNSET)
        member_type: MemberTypes | Unset
        if isinstance(_member_type, Unset):
            member_type = UNSET
        else:
            member_type = MemberTypes(_member_type)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        _declaring_type = d.pop("DeclaringType", UNSET)
        declaring_type: Type | Unset
        if isinstance(_declaring_type, Unset):
            declaring_type = UNSET
        else:
            declaring_type = Type.from_dict(_declaring_type)

        _reflected_type = d.pop("ReflectedType", UNSET)
        reflected_type: Type | Unset
        if isinstance(_reflected_type, Unset):
            reflected_type = UNSET
        else:
            reflected_type = Type.from_dict(_reflected_type)

        _module = d.pop("Module", UNSET)
        module: Module | Unset
        if isinstance(_module, Unset):
            module = UNSET
        else:
            module = Module.from_dict(_module)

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

        is_collectible = d.pop("IsCollectible", UNSET)

        metadata_token = d.pop("MetadataToken", UNSET)

        member_info = cls(
            member_type=member_type,
            name=name,
            declaring_type=declaring_type,
            reflected_type=reflected_type,
            module=module,
            custom_attributes=custom_attributes,
            is_collectible=is_collectible,
            metadata_token=metadata_token,
        )

        return member_info

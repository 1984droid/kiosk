from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.field_attributes import FieldAttributes
from ..models.member_types import MemberTypes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_attribute_data import CustomAttributeData
    from ..models.module import Module
    from ..models.runtime_field_handle import RuntimeFieldHandle
    from ..models.type_ import Type


T = TypeVar("T", bound="FieldInfo")


@_attrs_define
class FieldInfo:
    name: None | str | Unset = UNSET
    declaring_type: Type | Unset = UNSET
    reflected_type: Type | Unset = UNSET
    module: Module | Unset = UNSET
    custom_attributes: list[CustomAttributeData] | None | Unset = UNSET
    is_collectible: bool | Unset = UNSET
    metadata_token: int | Unset = UNSET
    member_type: MemberTypes | Unset = UNSET
    attributes: FieldAttributes | Unset = UNSET
    field_type: Type | Unset = UNSET
    is_init_only: bool | Unset = UNSET
    is_literal: bool | Unset = UNSET
    is_not_serialized: bool | Unset = UNSET
    is_pinvoke_impl: bool | Unset = UNSET
    is_special_name: bool | Unset = UNSET
    is_static: bool | Unset = UNSET
    is_assembly: bool | Unset = UNSET
    is_family: bool | Unset = UNSET
    is_family_and_assembly: bool | Unset = UNSET
    is_family_or_assembly: bool | Unset = UNSET
    is_private: bool | Unset = UNSET
    is_public: bool | Unset = UNSET
    is_security_critical: bool | Unset = UNSET
    is_security_safe_critical: bool | Unset = UNSET
    is_security_transparent: bool | Unset = UNSET
    field_handle: RuntimeFieldHandle | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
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

        member_type: str | Unset = UNSET
        if not isinstance(self.member_type, Unset):
            member_type = self.member_type.value

        attributes: str | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.value

        field_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_type, Unset):
            field_type = self.field_type.to_dict()

        is_init_only = self.is_init_only

        is_literal = self.is_literal

        is_not_serialized = self.is_not_serialized

        is_pinvoke_impl = self.is_pinvoke_impl

        is_special_name = self.is_special_name

        is_static = self.is_static

        is_assembly = self.is_assembly

        is_family = self.is_family

        is_family_and_assembly = self.is_family_and_assembly

        is_family_or_assembly = self.is_family_or_assembly

        is_private = self.is_private

        is_public = self.is_public

        is_security_critical = self.is_security_critical

        is_security_safe_critical = self.is_security_safe_critical

        is_security_transparent = self.is_security_transparent

        field_handle: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_handle, Unset):
            field_handle = self.field_handle.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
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
        if member_type is not UNSET:
            field_dict["MemberType"] = member_type
        if attributes is not UNSET:
            field_dict["Attributes"] = attributes
        if field_type is not UNSET:
            field_dict["FieldType"] = field_type
        if is_init_only is not UNSET:
            field_dict["IsInitOnly"] = is_init_only
        if is_literal is not UNSET:
            field_dict["IsLiteral"] = is_literal
        if is_not_serialized is not UNSET:
            field_dict["IsNotSerialized"] = is_not_serialized
        if is_pinvoke_impl is not UNSET:
            field_dict["IsPinvokeImpl"] = is_pinvoke_impl
        if is_special_name is not UNSET:
            field_dict["IsSpecialName"] = is_special_name
        if is_static is not UNSET:
            field_dict["IsStatic"] = is_static
        if is_assembly is not UNSET:
            field_dict["IsAssembly"] = is_assembly
        if is_family is not UNSET:
            field_dict["IsFamily"] = is_family
        if is_family_and_assembly is not UNSET:
            field_dict["IsFamilyAndAssembly"] = is_family_and_assembly
        if is_family_or_assembly is not UNSET:
            field_dict["IsFamilyOrAssembly"] = is_family_or_assembly
        if is_private is not UNSET:
            field_dict["IsPrivate"] = is_private
        if is_public is not UNSET:
            field_dict["IsPublic"] = is_public
        if is_security_critical is not UNSET:
            field_dict["IsSecurityCritical"] = is_security_critical
        if is_security_safe_critical is not UNSET:
            field_dict["IsSecuritySafeCritical"] = is_security_safe_critical
        if is_security_transparent is not UNSET:
            field_dict["IsSecurityTransparent"] = is_security_transparent
        if field_handle is not UNSET:
            field_dict["FieldHandle"] = field_handle

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_attribute_data import CustomAttributeData
        from ..models.module import Module
        from ..models.runtime_field_handle import RuntimeFieldHandle
        from ..models.type_ import Type

        d = dict(src_dict)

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

        _member_type = d.pop("MemberType", UNSET)
        member_type: MemberTypes | Unset
        if isinstance(_member_type, Unset):
            member_type = UNSET
        else:
            member_type = MemberTypes(_member_type)

        _attributes = d.pop("Attributes", UNSET)
        attributes: FieldAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = FieldAttributes(_attributes)

        _field_type = d.pop("FieldType", UNSET)
        field_type: Type | Unset
        if isinstance(_field_type, Unset):
            field_type = UNSET
        else:
            field_type = Type.from_dict(_field_type)

        is_init_only = d.pop("IsInitOnly", UNSET)

        is_literal = d.pop("IsLiteral", UNSET)

        is_not_serialized = d.pop("IsNotSerialized", UNSET)

        is_pinvoke_impl = d.pop("IsPinvokeImpl", UNSET)

        is_special_name = d.pop("IsSpecialName", UNSET)

        is_static = d.pop("IsStatic", UNSET)

        is_assembly = d.pop("IsAssembly", UNSET)

        is_family = d.pop("IsFamily", UNSET)

        is_family_and_assembly = d.pop("IsFamilyAndAssembly", UNSET)

        is_family_or_assembly = d.pop("IsFamilyOrAssembly", UNSET)

        is_private = d.pop("IsPrivate", UNSET)

        is_public = d.pop("IsPublic", UNSET)

        is_security_critical = d.pop("IsSecurityCritical", UNSET)

        is_security_safe_critical = d.pop("IsSecuritySafeCritical", UNSET)

        is_security_transparent = d.pop("IsSecurityTransparent", UNSET)

        _field_handle = d.pop("FieldHandle", UNSET)
        field_handle: RuntimeFieldHandle | Unset
        if isinstance(_field_handle, Unset):
            field_handle = UNSET
        else:
            field_handle = RuntimeFieldHandle.from_dict(_field_handle)

        field_info = cls(
            name=name,
            declaring_type=declaring_type,
            reflected_type=reflected_type,
            module=module,
            custom_attributes=custom_attributes,
            is_collectible=is_collectible,
            metadata_token=metadata_token,
            member_type=member_type,
            attributes=attributes,
            field_type=field_type,
            is_init_only=is_init_only,
            is_literal=is_literal,
            is_not_serialized=is_not_serialized,
            is_pinvoke_impl=is_pinvoke_impl,
            is_special_name=is_special_name,
            is_static=is_static,
            is_assembly=is_assembly,
            is_family=is_family,
            is_family_and_assembly=is_family_and_assembly,
            is_family_or_assembly=is_family_or_assembly,
            is_private=is_private,
            is_public=is_public,
            is_security_critical=is_security_critical,
            is_security_safe_critical=is_security_safe_critical,
            is_security_transparent=is_security_transparent,
            field_handle=field_handle,
        )

        return field_info

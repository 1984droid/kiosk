from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.calling_conventions import CallingConventions
from ..models.member_types import MemberTypes
from ..models.method_attributes import MethodAttributes
from ..models.method_impl_attributes import MethodImplAttributes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_attribute_data import CustomAttributeData
    from ..models.i_custom_attribute_provider import ICustomAttributeProvider
    from ..models.module import Module
    from ..models.parameter_info import ParameterInfo
    from ..models.runtime_method_handle import RuntimeMethodHandle
    from ..models.type_ import Type


T = TypeVar("T", bound="MethodInfo")


@_attrs_define
class MethodInfo:
    name: None | str | Unset = UNSET
    declaring_type: Type | Unset = UNSET
    reflected_type: Type | Unset = UNSET
    module: Module | Unset = UNSET
    custom_attributes: list[CustomAttributeData] | None | Unset = UNSET
    is_collectible: bool | Unset = UNSET
    metadata_token: int | Unset = UNSET
    attributes: MethodAttributes | Unset = UNSET
    method_implementation_flags: MethodImplAttributes | Unset = UNSET
    calling_convention: CallingConventions | Unset = UNSET
    is_abstract: bool | Unset = UNSET
    is_constructor: bool | Unset = UNSET
    is_final: bool | Unset = UNSET
    is_hide_by_sig: bool | Unset = UNSET
    is_special_name: bool | Unset = UNSET
    is_static: bool | Unset = UNSET
    is_virtual: bool | Unset = UNSET
    is_assembly: bool | Unset = UNSET
    is_family: bool | Unset = UNSET
    is_family_and_assembly: bool | Unset = UNSET
    is_family_or_assembly: bool | Unset = UNSET
    is_private: bool | Unset = UNSET
    is_public: bool | Unset = UNSET
    is_constructed_generic_method: bool | Unset = UNSET
    is_generic_method: bool | Unset = UNSET
    is_generic_method_definition: bool | Unset = UNSET
    contains_generic_parameters: bool | Unset = UNSET
    method_handle: RuntimeMethodHandle | Unset = UNSET
    is_security_critical: bool | Unset = UNSET
    is_security_safe_critical: bool | Unset = UNSET
    is_security_transparent: bool | Unset = UNSET
    member_type: MemberTypes | Unset = UNSET
    return_parameter: ParameterInfo | Unset = UNSET
    return_type: Type | Unset = UNSET
    return_type_custom_attributes: ICustomAttributeProvider | Unset = UNSET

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

        attributes: str | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.value

        method_implementation_flags: str | Unset = UNSET
        if not isinstance(self.method_implementation_flags, Unset):
            method_implementation_flags = self.method_implementation_flags.value

        calling_convention: str | Unset = UNSET
        if not isinstance(self.calling_convention, Unset):
            calling_convention = self.calling_convention.value

        is_abstract = self.is_abstract

        is_constructor = self.is_constructor

        is_final = self.is_final

        is_hide_by_sig = self.is_hide_by_sig

        is_special_name = self.is_special_name

        is_static = self.is_static

        is_virtual = self.is_virtual

        is_assembly = self.is_assembly

        is_family = self.is_family

        is_family_and_assembly = self.is_family_and_assembly

        is_family_or_assembly = self.is_family_or_assembly

        is_private = self.is_private

        is_public = self.is_public

        is_constructed_generic_method = self.is_constructed_generic_method

        is_generic_method = self.is_generic_method

        is_generic_method_definition = self.is_generic_method_definition

        contains_generic_parameters = self.contains_generic_parameters

        method_handle: dict[str, Any] | Unset = UNSET
        if not isinstance(self.method_handle, Unset):
            method_handle = self.method_handle.to_dict()

        is_security_critical = self.is_security_critical

        is_security_safe_critical = self.is_security_safe_critical

        is_security_transparent = self.is_security_transparent

        member_type: str | Unset = UNSET
        if not isinstance(self.member_type, Unset):
            member_type = self.member_type.value

        return_parameter: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_parameter, Unset):
            return_parameter = self.return_parameter.to_dict()

        return_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_type, Unset):
            return_type = self.return_type.to_dict()

        return_type_custom_attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.return_type_custom_attributes, Unset):
            return_type_custom_attributes = self.return_type_custom_attributes.to_dict()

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
        if attributes is not UNSET:
            field_dict["Attributes"] = attributes
        if method_implementation_flags is not UNSET:
            field_dict["MethodImplementationFlags"] = method_implementation_flags
        if calling_convention is not UNSET:
            field_dict["CallingConvention"] = calling_convention
        if is_abstract is not UNSET:
            field_dict["IsAbstract"] = is_abstract
        if is_constructor is not UNSET:
            field_dict["IsConstructor"] = is_constructor
        if is_final is not UNSET:
            field_dict["IsFinal"] = is_final
        if is_hide_by_sig is not UNSET:
            field_dict["IsHideBySig"] = is_hide_by_sig
        if is_special_name is not UNSET:
            field_dict["IsSpecialName"] = is_special_name
        if is_static is not UNSET:
            field_dict["IsStatic"] = is_static
        if is_virtual is not UNSET:
            field_dict["IsVirtual"] = is_virtual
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
        if is_constructed_generic_method is not UNSET:
            field_dict["IsConstructedGenericMethod"] = is_constructed_generic_method
        if is_generic_method is not UNSET:
            field_dict["IsGenericMethod"] = is_generic_method
        if is_generic_method_definition is not UNSET:
            field_dict["IsGenericMethodDefinition"] = is_generic_method_definition
        if contains_generic_parameters is not UNSET:
            field_dict["ContainsGenericParameters"] = contains_generic_parameters
        if method_handle is not UNSET:
            field_dict["MethodHandle"] = method_handle
        if is_security_critical is not UNSET:
            field_dict["IsSecurityCritical"] = is_security_critical
        if is_security_safe_critical is not UNSET:
            field_dict["IsSecuritySafeCritical"] = is_security_safe_critical
        if is_security_transparent is not UNSET:
            field_dict["IsSecurityTransparent"] = is_security_transparent
        if member_type is not UNSET:
            field_dict["MemberType"] = member_type
        if return_parameter is not UNSET:
            field_dict["ReturnParameter"] = return_parameter
        if return_type is not UNSET:
            field_dict["ReturnType"] = return_type
        if return_type_custom_attributes is not UNSET:
            field_dict["ReturnTypeCustomAttributes"] = return_type_custom_attributes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_attribute_data import CustomAttributeData
        from ..models.i_custom_attribute_provider import ICustomAttributeProvider
        from ..models.module import Module
        from ..models.parameter_info import ParameterInfo
        from ..models.runtime_method_handle import RuntimeMethodHandle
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

        _attributes = d.pop("Attributes", UNSET)
        attributes: MethodAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = MethodAttributes(_attributes)

        _method_implementation_flags = d.pop("MethodImplementationFlags", UNSET)
        method_implementation_flags: MethodImplAttributes | Unset
        if isinstance(_method_implementation_flags, Unset):
            method_implementation_flags = UNSET
        else:
            method_implementation_flags = MethodImplAttributes(_method_implementation_flags)

        _calling_convention = d.pop("CallingConvention", UNSET)
        calling_convention: CallingConventions | Unset
        if isinstance(_calling_convention, Unset):
            calling_convention = UNSET
        else:
            calling_convention = CallingConventions(_calling_convention)

        is_abstract = d.pop("IsAbstract", UNSET)

        is_constructor = d.pop("IsConstructor", UNSET)

        is_final = d.pop("IsFinal", UNSET)

        is_hide_by_sig = d.pop("IsHideBySig", UNSET)

        is_special_name = d.pop("IsSpecialName", UNSET)

        is_static = d.pop("IsStatic", UNSET)

        is_virtual = d.pop("IsVirtual", UNSET)

        is_assembly = d.pop("IsAssembly", UNSET)

        is_family = d.pop("IsFamily", UNSET)

        is_family_and_assembly = d.pop("IsFamilyAndAssembly", UNSET)

        is_family_or_assembly = d.pop("IsFamilyOrAssembly", UNSET)

        is_private = d.pop("IsPrivate", UNSET)

        is_public = d.pop("IsPublic", UNSET)

        is_constructed_generic_method = d.pop("IsConstructedGenericMethod", UNSET)

        is_generic_method = d.pop("IsGenericMethod", UNSET)

        is_generic_method_definition = d.pop("IsGenericMethodDefinition", UNSET)

        contains_generic_parameters = d.pop("ContainsGenericParameters", UNSET)

        _method_handle = d.pop("MethodHandle", UNSET)
        method_handle: RuntimeMethodHandle | Unset
        if isinstance(_method_handle, Unset):
            method_handle = UNSET
        else:
            method_handle = RuntimeMethodHandle.from_dict(_method_handle)

        is_security_critical = d.pop("IsSecurityCritical", UNSET)

        is_security_safe_critical = d.pop("IsSecuritySafeCritical", UNSET)

        is_security_transparent = d.pop("IsSecurityTransparent", UNSET)

        _member_type = d.pop("MemberType", UNSET)
        member_type: MemberTypes | Unset
        if isinstance(_member_type, Unset):
            member_type = UNSET
        else:
            member_type = MemberTypes(_member_type)

        _return_parameter = d.pop("ReturnParameter", UNSET)
        return_parameter: ParameterInfo | Unset
        if isinstance(_return_parameter, Unset):
            return_parameter = UNSET
        else:
            return_parameter = ParameterInfo.from_dict(_return_parameter)

        _return_type = d.pop("ReturnType", UNSET)
        return_type: Type | Unset
        if isinstance(_return_type, Unset):
            return_type = UNSET
        else:
            return_type = Type.from_dict(_return_type)

        _return_type_custom_attributes = d.pop("ReturnTypeCustomAttributes", UNSET)
        return_type_custom_attributes: ICustomAttributeProvider | Unset
        if isinstance(_return_type_custom_attributes, Unset):
            return_type_custom_attributes = UNSET
        else:
            return_type_custom_attributes = ICustomAttributeProvider.from_dict(_return_type_custom_attributes)

        method_info = cls(
            name=name,
            declaring_type=declaring_type,
            reflected_type=reflected_type,
            module=module,
            custom_attributes=custom_attributes,
            is_collectible=is_collectible,
            metadata_token=metadata_token,
            attributes=attributes,
            method_implementation_flags=method_implementation_flags,
            calling_convention=calling_convention,
            is_abstract=is_abstract,
            is_constructor=is_constructor,
            is_final=is_final,
            is_hide_by_sig=is_hide_by_sig,
            is_special_name=is_special_name,
            is_static=is_static,
            is_virtual=is_virtual,
            is_assembly=is_assembly,
            is_family=is_family,
            is_family_and_assembly=is_family_and_assembly,
            is_family_or_assembly=is_family_or_assembly,
            is_private=is_private,
            is_public=is_public,
            is_constructed_generic_method=is_constructed_generic_method,
            is_generic_method=is_generic_method,
            is_generic_method_definition=is_generic_method_definition,
            contains_generic_parameters=contains_generic_parameters,
            method_handle=method_handle,
            is_security_critical=is_security_critical,
            is_security_safe_critical=is_security_safe_critical,
            is_security_transparent=is_security_transparent,
            member_type=member_type,
            return_parameter=return_parameter,
            return_type=return_type,
            return_type_custom_attributes=return_type_custom_attributes,
        )

        return method_info

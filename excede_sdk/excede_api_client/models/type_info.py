from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.generic_parameter_attributes import GenericParameterAttributes
from ..models.member_types import MemberTypes
from ..models.type_attributes import TypeAttributes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.assembly import Assembly
    from ..models.constructor_info import ConstructorInfo
    from ..models.custom_attribute_data import CustomAttributeData
    from ..models.event_info import EventInfo
    from ..models.field_info import FieldInfo
    from ..models.member_info import MemberInfo
    from ..models.method_base import MethodBase
    from ..models.method_info import MethodInfo
    from ..models.module import Module
    from ..models.property_info import PropertyInfo
    from ..models.runtime_type_handle import RuntimeTypeHandle
    from ..models.struct_layout_attribute import StructLayoutAttribute
    from ..models.type_ import Type


T = TypeVar("T", bound="TypeInfo")


@_attrs_define
class TypeInfo:
    name: None | str | Unset = UNSET
    custom_attributes: list[CustomAttributeData] | None | Unset = UNSET
    is_collectible: bool | Unset = UNSET
    metadata_token: int | Unset = UNSET
    is_interface: bool | Unset = UNSET
    member_type: MemberTypes | Unset = UNSET
    namespace: None | str | Unset = UNSET
    assembly_qualified_name: None | str | Unset = UNSET
    full_name: None | str | Unset = UNSET
    assembly: Assembly | Unset = UNSET
    module: Module | Unset = UNSET
    is_nested: bool | Unset = UNSET
    declaring_type: Type | Unset = UNSET
    declaring_method: MethodBase | Unset = UNSET
    reflected_type: Type | Unset = UNSET
    underlying_system_type: Type | Unset = UNSET
    is_type_definition: bool | Unset = UNSET
    is_array: bool | Unset = UNSET
    is_by_ref: bool | Unset = UNSET
    is_pointer: bool | Unset = UNSET
    is_constructed_generic_type: bool | Unset = UNSET
    is_generic_parameter: bool | Unset = UNSET
    is_generic_type_parameter: bool | Unset = UNSET
    is_generic_method_parameter: bool | Unset = UNSET
    is_generic_type: bool | Unset = UNSET
    is_generic_type_definition: bool | Unset = UNSET
    is_sz_array: bool | Unset = UNSET
    is_variable_bound_array: bool | Unset = UNSET
    is_by_ref_like: bool | Unset = UNSET
    is_function_pointer: bool | Unset = UNSET
    is_unmanaged_function_pointer: bool | Unset = UNSET
    has_element_type: bool | Unset = UNSET
    generic_type_arguments: list[Type] | None | Unset = UNSET
    generic_parameter_position: int | Unset = UNSET
    generic_parameter_attributes: GenericParameterAttributes | Unset = UNSET
    attributes: TypeAttributes | Unset = UNSET
    is_abstract: bool | Unset = UNSET
    is_import: bool | Unset = UNSET
    is_sealed: bool | Unset = UNSET
    is_special_name: bool | Unset = UNSET
    is_class: bool | Unset = UNSET
    is_nested_assembly: bool | Unset = UNSET
    is_nested_fam_and_assem: bool | Unset = UNSET
    is_nested_family: bool | Unset = UNSET
    is_nested_fam_or_assem: bool | Unset = UNSET
    is_nested_private: bool | Unset = UNSET
    is_nested_public: bool | Unset = UNSET
    is_not_public: bool | Unset = UNSET
    is_public: bool | Unset = UNSET
    is_auto_layout: bool | Unset = UNSET
    is_explicit_layout: bool | Unset = UNSET
    is_layout_sequential: bool | Unset = UNSET
    is_ansi_class: bool | Unset = UNSET
    is_auto_class: bool | Unset = UNSET
    is_unicode_class: bool | Unset = UNSET
    is_com_object: bool | Unset = UNSET
    is_contextful: bool | Unset = UNSET
    is_enum: bool | Unset = UNSET
    is_marshal_by_ref: bool | Unset = UNSET
    is_primitive: bool | Unset = UNSET
    is_value_type: bool | Unset = UNSET
    is_signature_type: bool | Unset = UNSET
    is_security_critical: bool | Unset = UNSET
    is_security_safe_critical: bool | Unset = UNSET
    is_security_transparent: bool | Unset = UNSET
    struct_layout_attribute: StructLayoutAttribute | Unset = UNSET
    type_initializer: ConstructorInfo | Unset = UNSET
    type_handle: RuntimeTypeHandle | Unset = UNSET
    guid: UUID | Unset = UNSET
    base_type: Type | Unset = UNSET
    is_serializable: bool | Unset = UNSET
    contains_generic_parameters: bool | Unset = UNSET
    is_visible: bool | Unset = UNSET
    generic_type_parameters: list[Type] | None | Unset = UNSET
    declared_constructors: list[ConstructorInfo] | None | Unset = UNSET
    declared_events: list[EventInfo] | None | Unset = UNSET
    declared_fields: list[FieldInfo] | None | Unset = UNSET
    declared_members: list[MemberInfo] | None | Unset = UNSET
    declared_methods: list[MethodInfo] | None | Unset = UNSET
    declared_nested_types: list[TypeInfo] | None | Unset = UNSET
    declared_properties: list[PropertyInfo] | None | Unset = UNSET
    implemented_interfaces: list[Type] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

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

        is_interface = self.is_interface

        member_type: str | Unset = UNSET
        if not isinstance(self.member_type, Unset):
            member_type = self.member_type.value

        namespace: None | str | Unset
        if isinstance(self.namespace, Unset):
            namespace = UNSET
        else:
            namespace = self.namespace

        assembly_qualified_name: None | str | Unset
        if isinstance(self.assembly_qualified_name, Unset):
            assembly_qualified_name = UNSET
        else:
            assembly_qualified_name = self.assembly_qualified_name

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        assembly: dict[str, Any] | Unset = UNSET
        if not isinstance(self.assembly, Unset):
            assembly = self.assembly.to_dict()

        module: dict[str, Any] | Unset = UNSET
        if not isinstance(self.module, Unset):
            module = self.module.to_dict()

        is_nested = self.is_nested

        declaring_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.declaring_type, Unset):
            declaring_type = self.declaring_type.to_dict()

        declaring_method: dict[str, Any] | Unset = UNSET
        if not isinstance(self.declaring_method, Unset):
            declaring_method = self.declaring_method.to_dict()

        reflected_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reflected_type, Unset):
            reflected_type = self.reflected_type.to_dict()

        underlying_system_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.underlying_system_type, Unset):
            underlying_system_type = self.underlying_system_type.to_dict()

        is_type_definition = self.is_type_definition

        is_array = self.is_array

        is_by_ref = self.is_by_ref

        is_pointer = self.is_pointer

        is_constructed_generic_type = self.is_constructed_generic_type

        is_generic_parameter = self.is_generic_parameter

        is_generic_type_parameter = self.is_generic_type_parameter

        is_generic_method_parameter = self.is_generic_method_parameter

        is_generic_type = self.is_generic_type

        is_generic_type_definition = self.is_generic_type_definition

        is_sz_array = self.is_sz_array

        is_variable_bound_array = self.is_variable_bound_array

        is_by_ref_like = self.is_by_ref_like

        is_function_pointer = self.is_function_pointer

        is_unmanaged_function_pointer = self.is_unmanaged_function_pointer

        has_element_type = self.has_element_type

        generic_type_arguments: list[dict[str, Any]] | None | Unset
        if isinstance(self.generic_type_arguments, Unset):
            generic_type_arguments = UNSET
        elif isinstance(self.generic_type_arguments, list):
            generic_type_arguments = []
            for generic_type_arguments_type_0_item_data in self.generic_type_arguments:
                generic_type_arguments_type_0_item = generic_type_arguments_type_0_item_data.to_dict()
                generic_type_arguments.append(generic_type_arguments_type_0_item)

        else:
            generic_type_arguments = self.generic_type_arguments

        generic_parameter_position = self.generic_parameter_position

        generic_parameter_attributes: str | Unset = UNSET
        if not isinstance(self.generic_parameter_attributes, Unset):
            generic_parameter_attributes = self.generic_parameter_attributes.value

        attributes: str | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.value

        is_abstract = self.is_abstract

        is_import = self.is_import

        is_sealed = self.is_sealed

        is_special_name = self.is_special_name

        is_class = self.is_class

        is_nested_assembly = self.is_nested_assembly

        is_nested_fam_and_assem = self.is_nested_fam_and_assem

        is_nested_family = self.is_nested_family

        is_nested_fam_or_assem = self.is_nested_fam_or_assem

        is_nested_private = self.is_nested_private

        is_nested_public = self.is_nested_public

        is_not_public = self.is_not_public

        is_public = self.is_public

        is_auto_layout = self.is_auto_layout

        is_explicit_layout = self.is_explicit_layout

        is_layout_sequential = self.is_layout_sequential

        is_ansi_class = self.is_ansi_class

        is_auto_class = self.is_auto_class

        is_unicode_class = self.is_unicode_class

        is_com_object = self.is_com_object

        is_contextful = self.is_contextful

        is_enum = self.is_enum

        is_marshal_by_ref = self.is_marshal_by_ref

        is_primitive = self.is_primitive

        is_value_type = self.is_value_type

        is_signature_type = self.is_signature_type

        is_security_critical = self.is_security_critical

        is_security_safe_critical = self.is_security_safe_critical

        is_security_transparent = self.is_security_transparent

        struct_layout_attribute: dict[str, Any] | Unset = UNSET
        if not isinstance(self.struct_layout_attribute, Unset):
            struct_layout_attribute = self.struct_layout_attribute.to_dict()

        type_initializer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.type_initializer, Unset):
            type_initializer = self.type_initializer.to_dict()

        type_handle: dict[str, Any] | Unset = UNSET
        if not isinstance(self.type_handle, Unset):
            type_handle = self.type_handle.to_dict()

        guid: str | Unset = UNSET
        if not isinstance(self.guid, Unset):
            guid = str(self.guid)

        base_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base_type, Unset):
            base_type = self.base_type.to_dict()

        is_serializable = self.is_serializable

        contains_generic_parameters = self.contains_generic_parameters

        is_visible = self.is_visible

        generic_type_parameters: list[dict[str, Any]] | None | Unset
        if isinstance(self.generic_type_parameters, Unset):
            generic_type_parameters = UNSET
        elif isinstance(self.generic_type_parameters, list):
            generic_type_parameters = []
            for generic_type_parameters_type_0_item_data in self.generic_type_parameters:
                generic_type_parameters_type_0_item = generic_type_parameters_type_0_item_data.to_dict()
                generic_type_parameters.append(generic_type_parameters_type_0_item)

        else:
            generic_type_parameters = self.generic_type_parameters

        declared_constructors: list[dict[str, Any]] | None | Unset
        if isinstance(self.declared_constructors, Unset):
            declared_constructors = UNSET
        elif isinstance(self.declared_constructors, list):
            declared_constructors = []
            for declared_constructors_type_0_item_data in self.declared_constructors:
                declared_constructors_type_0_item = declared_constructors_type_0_item_data.to_dict()
                declared_constructors.append(declared_constructors_type_0_item)

        else:
            declared_constructors = self.declared_constructors

        declared_events: list[dict[str, Any]] | None | Unset
        if isinstance(self.declared_events, Unset):
            declared_events = UNSET
        elif isinstance(self.declared_events, list):
            declared_events = []
            for declared_events_type_0_item_data in self.declared_events:
                declared_events_type_0_item = declared_events_type_0_item_data.to_dict()
                declared_events.append(declared_events_type_0_item)

        else:
            declared_events = self.declared_events

        declared_fields: list[dict[str, Any]] | None | Unset
        if isinstance(self.declared_fields, Unset):
            declared_fields = UNSET
        elif isinstance(self.declared_fields, list):
            declared_fields = []
            for declared_fields_type_0_item_data in self.declared_fields:
                declared_fields_type_0_item = declared_fields_type_0_item_data.to_dict()
                declared_fields.append(declared_fields_type_0_item)

        else:
            declared_fields = self.declared_fields

        declared_members: list[dict[str, Any]] | None | Unset
        if isinstance(self.declared_members, Unset):
            declared_members = UNSET
        elif isinstance(self.declared_members, list):
            declared_members = []
            for declared_members_type_0_item_data in self.declared_members:
                declared_members_type_0_item = declared_members_type_0_item_data.to_dict()
                declared_members.append(declared_members_type_0_item)

        else:
            declared_members = self.declared_members

        declared_methods: list[dict[str, Any]] | None | Unset
        if isinstance(self.declared_methods, Unset):
            declared_methods = UNSET
        elif isinstance(self.declared_methods, list):
            declared_methods = []
            for declared_methods_type_0_item_data in self.declared_methods:
                declared_methods_type_0_item = declared_methods_type_0_item_data.to_dict()
                declared_methods.append(declared_methods_type_0_item)

        else:
            declared_methods = self.declared_methods

        declared_nested_types: list[dict[str, Any]] | None | Unset
        if isinstance(self.declared_nested_types, Unset):
            declared_nested_types = UNSET
        elif isinstance(self.declared_nested_types, list):
            declared_nested_types = []
            for declared_nested_types_type_0_item_data in self.declared_nested_types:
                declared_nested_types_type_0_item = declared_nested_types_type_0_item_data.to_dict()
                declared_nested_types.append(declared_nested_types_type_0_item)

        else:
            declared_nested_types = self.declared_nested_types

        declared_properties: list[dict[str, Any]] | None | Unset
        if isinstance(self.declared_properties, Unset):
            declared_properties = UNSET
        elif isinstance(self.declared_properties, list):
            declared_properties = []
            for declared_properties_type_0_item_data in self.declared_properties:
                declared_properties_type_0_item = declared_properties_type_0_item_data.to_dict()
                declared_properties.append(declared_properties_type_0_item)

        else:
            declared_properties = self.declared_properties

        implemented_interfaces: list[dict[str, Any]] | None | Unset
        if isinstance(self.implemented_interfaces, Unset):
            implemented_interfaces = UNSET
        elif isinstance(self.implemented_interfaces, list):
            implemented_interfaces = []
            for implemented_interfaces_type_0_item_data in self.implemented_interfaces:
                implemented_interfaces_type_0_item = implemented_interfaces_type_0_item_data.to_dict()
                implemented_interfaces.append(implemented_interfaces_type_0_item)

        else:
            implemented_interfaces = self.implemented_interfaces

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["Name"] = name
        if custom_attributes is not UNSET:
            field_dict["CustomAttributes"] = custom_attributes
        if is_collectible is not UNSET:
            field_dict["IsCollectible"] = is_collectible
        if metadata_token is not UNSET:
            field_dict["MetadataToken"] = metadata_token
        if is_interface is not UNSET:
            field_dict["IsInterface"] = is_interface
        if member_type is not UNSET:
            field_dict["MemberType"] = member_type
        if namespace is not UNSET:
            field_dict["Namespace"] = namespace
        if assembly_qualified_name is not UNSET:
            field_dict["AssemblyQualifiedName"] = assembly_qualified_name
        if full_name is not UNSET:
            field_dict["FullName"] = full_name
        if assembly is not UNSET:
            field_dict["Assembly"] = assembly
        if module is not UNSET:
            field_dict["Module"] = module
        if is_nested is not UNSET:
            field_dict["IsNested"] = is_nested
        if declaring_type is not UNSET:
            field_dict["DeclaringType"] = declaring_type
        if declaring_method is not UNSET:
            field_dict["DeclaringMethod"] = declaring_method
        if reflected_type is not UNSET:
            field_dict["ReflectedType"] = reflected_type
        if underlying_system_type is not UNSET:
            field_dict["UnderlyingSystemType"] = underlying_system_type
        if is_type_definition is not UNSET:
            field_dict["IsTypeDefinition"] = is_type_definition
        if is_array is not UNSET:
            field_dict["IsArray"] = is_array
        if is_by_ref is not UNSET:
            field_dict["IsByRef"] = is_by_ref
        if is_pointer is not UNSET:
            field_dict["IsPointer"] = is_pointer
        if is_constructed_generic_type is not UNSET:
            field_dict["IsConstructedGenericType"] = is_constructed_generic_type
        if is_generic_parameter is not UNSET:
            field_dict["IsGenericParameter"] = is_generic_parameter
        if is_generic_type_parameter is not UNSET:
            field_dict["IsGenericTypeParameter"] = is_generic_type_parameter
        if is_generic_method_parameter is not UNSET:
            field_dict["IsGenericMethodParameter"] = is_generic_method_parameter
        if is_generic_type is not UNSET:
            field_dict["IsGenericType"] = is_generic_type
        if is_generic_type_definition is not UNSET:
            field_dict["IsGenericTypeDefinition"] = is_generic_type_definition
        if is_sz_array is not UNSET:
            field_dict["IsSZArray"] = is_sz_array
        if is_variable_bound_array is not UNSET:
            field_dict["IsVariableBoundArray"] = is_variable_bound_array
        if is_by_ref_like is not UNSET:
            field_dict["IsByRefLike"] = is_by_ref_like
        if is_function_pointer is not UNSET:
            field_dict["IsFunctionPointer"] = is_function_pointer
        if is_unmanaged_function_pointer is not UNSET:
            field_dict["IsUnmanagedFunctionPointer"] = is_unmanaged_function_pointer
        if has_element_type is not UNSET:
            field_dict["HasElementType"] = has_element_type
        if generic_type_arguments is not UNSET:
            field_dict["GenericTypeArguments"] = generic_type_arguments
        if generic_parameter_position is not UNSET:
            field_dict["GenericParameterPosition"] = generic_parameter_position
        if generic_parameter_attributes is not UNSET:
            field_dict["GenericParameterAttributes"] = generic_parameter_attributes
        if attributes is not UNSET:
            field_dict["Attributes"] = attributes
        if is_abstract is not UNSET:
            field_dict["IsAbstract"] = is_abstract
        if is_import is not UNSET:
            field_dict["IsImport"] = is_import
        if is_sealed is not UNSET:
            field_dict["IsSealed"] = is_sealed
        if is_special_name is not UNSET:
            field_dict["IsSpecialName"] = is_special_name
        if is_class is not UNSET:
            field_dict["IsClass"] = is_class
        if is_nested_assembly is not UNSET:
            field_dict["IsNestedAssembly"] = is_nested_assembly
        if is_nested_fam_and_assem is not UNSET:
            field_dict["IsNestedFamANDAssem"] = is_nested_fam_and_assem
        if is_nested_family is not UNSET:
            field_dict["IsNestedFamily"] = is_nested_family
        if is_nested_fam_or_assem is not UNSET:
            field_dict["IsNestedFamORAssem"] = is_nested_fam_or_assem
        if is_nested_private is not UNSET:
            field_dict["IsNestedPrivate"] = is_nested_private
        if is_nested_public is not UNSET:
            field_dict["IsNestedPublic"] = is_nested_public
        if is_not_public is not UNSET:
            field_dict["IsNotPublic"] = is_not_public
        if is_public is not UNSET:
            field_dict["IsPublic"] = is_public
        if is_auto_layout is not UNSET:
            field_dict["IsAutoLayout"] = is_auto_layout
        if is_explicit_layout is not UNSET:
            field_dict["IsExplicitLayout"] = is_explicit_layout
        if is_layout_sequential is not UNSET:
            field_dict["IsLayoutSequential"] = is_layout_sequential
        if is_ansi_class is not UNSET:
            field_dict["IsAnsiClass"] = is_ansi_class
        if is_auto_class is not UNSET:
            field_dict["IsAutoClass"] = is_auto_class
        if is_unicode_class is not UNSET:
            field_dict["IsUnicodeClass"] = is_unicode_class
        if is_com_object is not UNSET:
            field_dict["IsCOMObject"] = is_com_object
        if is_contextful is not UNSET:
            field_dict["IsContextful"] = is_contextful
        if is_enum is not UNSET:
            field_dict["IsEnum"] = is_enum
        if is_marshal_by_ref is not UNSET:
            field_dict["IsMarshalByRef"] = is_marshal_by_ref
        if is_primitive is not UNSET:
            field_dict["IsPrimitive"] = is_primitive
        if is_value_type is not UNSET:
            field_dict["IsValueType"] = is_value_type
        if is_signature_type is not UNSET:
            field_dict["IsSignatureType"] = is_signature_type
        if is_security_critical is not UNSET:
            field_dict["IsSecurityCritical"] = is_security_critical
        if is_security_safe_critical is not UNSET:
            field_dict["IsSecuritySafeCritical"] = is_security_safe_critical
        if is_security_transparent is not UNSET:
            field_dict["IsSecurityTransparent"] = is_security_transparent
        if struct_layout_attribute is not UNSET:
            field_dict["StructLayoutAttribute"] = struct_layout_attribute
        if type_initializer is not UNSET:
            field_dict["TypeInitializer"] = type_initializer
        if type_handle is not UNSET:
            field_dict["TypeHandle"] = type_handle
        if guid is not UNSET:
            field_dict["GUID"] = guid
        if base_type is not UNSET:
            field_dict["BaseType"] = base_type
        if is_serializable is not UNSET:
            field_dict["IsSerializable"] = is_serializable
        if contains_generic_parameters is not UNSET:
            field_dict["ContainsGenericParameters"] = contains_generic_parameters
        if is_visible is not UNSET:
            field_dict["IsVisible"] = is_visible
        if generic_type_parameters is not UNSET:
            field_dict["GenericTypeParameters"] = generic_type_parameters
        if declared_constructors is not UNSET:
            field_dict["DeclaredConstructors"] = declared_constructors
        if declared_events is not UNSET:
            field_dict["DeclaredEvents"] = declared_events
        if declared_fields is not UNSET:
            field_dict["DeclaredFields"] = declared_fields
        if declared_members is not UNSET:
            field_dict["DeclaredMembers"] = declared_members
        if declared_methods is not UNSET:
            field_dict["DeclaredMethods"] = declared_methods
        if declared_nested_types is not UNSET:
            field_dict["DeclaredNestedTypes"] = declared_nested_types
        if declared_properties is not UNSET:
            field_dict["DeclaredProperties"] = declared_properties
        if implemented_interfaces is not UNSET:
            field_dict["ImplementedInterfaces"] = implemented_interfaces

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.assembly import Assembly
        from ..models.constructor_info import ConstructorInfo
        from ..models.custom_attribute_data import CustomAttributeData
        from ..models.event_info import EventInfo
        from ..models.field_info import FieldInfo
        from ..models.member_info import MemberInfo
        from ..models.method_base import MethodBase
        from ..models.method_info import MethodInfo
        from ..models.module import Module
        from ..models.property_info import PropertyInfo
        from ..models.runtime_type_handle import RuntimeTypeHandle
        from ..models.struct_layout_attribute import StructLayoutAttribute
        from ..models.type_ import Type

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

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

        is_interface = d.pop("IsInterface", UNSET)

        _member_type = d.pop("MemberType", UNSET)
        member_type: MemberTypes | Unset
        if isinstance(_member_type, Unset):
            member_type = UNSET
        else:
            member_type = MemberTypes(_member_type)

        def _parse_namespace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        namespace = _parse_namespace(d.pop("Namespace", UNSET))

        def _parse_assembly_qualified_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assembly_qualified_name = _parse_assembly_qualified_name(d.pop("AssemblyQualifiedName", UNSET))

        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("FullName", UNSET))

        _assembly = d.pop("Assembly", UNSET)
        assembly: Assembly | Unset
        if isinstance(_assembly, Unset):
            assembly = UNSET
        else:
            assembly = Assembly.from_dict(_assembly)

        _module = d.pop("Module", UNSET)
        module: Module | Unset
        if isinstance(_module, Unset):
            module = UNSET
        else:
            module = Module.from_dict(_module)

        is_nested = d.pop("IsNested", UNSET)

        _declaring_type = d.pop("DeclaringType", UNSET)
        declaring_type: Type | Unset
        if isinstance(_declaring_type, Unset):
            declaring_type = UNSET
        else:
            declaring_type = Type.from_dict(_declaring_type)

        _declaring_method = d.pop("DeclaringMethod", UNSET)
        declaring_method: MethodBase | Unset
        if isinstance(_declaring_method, Unset):
            declaring_method = UNSET
        else:
            declaring_method = MethodBase.from_dict(_declaring_method)

        _reflected_type = d.pop("ReflectedType", UNSET)
        reflected_type: Type | Unset
        if isinstance(_reflected_type, Unset):
            reflected_type = UNSET
        else:
            reflected_type = Type.from_dict(_reflected_type)

        _underlying_system_type = d.pop("UnderlyingSystemType", UNSET)
        underlying_system_type: Type | Unset
        if isinstance(_underlying_system_type, Unset):
            underlying_system_type = UNSET
        else:
            underlying_system_type = Type.from_dict(_underlying_system_type)

        is_type_definition = d.pop("IsTypeDefinition", UNSET)

        is_array = d.pop("IsArray", UNSET)

        is_by_ref = d.pop("IsByRef", UNSET)

        is_pointer = d.pop("IsPointer", UNSET)

        is_constructed_generic_type = d.pop("IsConstructedGenericType", UNSET)

        is_generic_parameter = d.pop("IsGenericParameter", UNSET)

        is_generic_type_parameter = d.pop("IsGenericTypeParameter", UNSET)

        is_generic_method_parameter = d.pop("IsGenericMethodParameter", UNSET)

        is_generic_type = d.pop("IsGenericType", UNSET)

        is_generic_type_definition = d.pop("IsGenericTypeDefinition", UNSET)

        is_sz_array = d.pop("IsSZArray", UNSET)

        is_variable_bound_array = d.pop("IsVariableBoundArray", UNSET)

        is_by_ref_like = d.pop("IsByRefLike", UNSET)

        is_function_pointer = d.pop("IsFunctionPointer", UNSET)

        is_unmanaged_function_pointer = d.pop("IsUnmanagedFunctionPointer", UNSET)

        has_element_type = d.pop("HasElementType", UNSET)

        def _parse_generic_type_arguments(data: object) -> list[Type] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                generic_type_arguments_type_0 = []
                _generic_type_arguments_type_0 = data
                for generic_type_arguments_type_0_item_data in _generic_type_arguments_type_0:
                    generic_type_arguments_type_0_item = Type.from_dict(generic_type_arguments_type_0_item_data)

                    generic_type_arguments_type_0.append(generic_type_arguments_type_0_item)

                return generic_type_arguments_type_0
            except:  # noqa: E722
                pass
            return cast(list[Type] | None | Unset, data)

        generic_type_arguments = _parse_generic_type_arguments(d.pop("GenericTypeArguments", UNSET))

        generic_parameter_position = d.pop("GenericParameterPosition", UNSET)

        _generic_parameter_attributes = d.pop("GenericParameterAttributes", UNSET)
        generic_parameter_attributes: GenericParameterAttributes | Unset
        if isinstance(_generic_parameter_attributes, Unset):
            generic_parameter_attributes = UNSET
        else:
            generic_parameter_attributes = GenericParameterAttributes(_generic_parameter_attributes)

        _attributes = d.pop("Attributes", UNSET)
        attributes: TypeAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = TypeAttributes(_attributes)

        is_abstract = d.pop("IsAbstract", UNSET)

        is_import = d.pop("IsImport", UNSET)

        is_sealed = d.pop("IsSealed", UNSET)

        is_special_name = d.pop("IsSpecialName", UNSET)

        is_class = d.pop("IsClass", UNSET)

        is_nested_assembly = d.pop("IsNestedAssembly", UNSET)

        is_nested_fam_and_assem = d.pop("IsNestedFamANDAssem", UNSET)

        is_nested_family = d.pop("IsNestedFamily", UNSET)

        is_nested_fam_or_assem = d.pop("IsNestedFamORAssem", UNSET)

        is_nested_private = d.pop("IsNestedPrivate", UNSET)

        is_nested_public = d.pop("IsNestedPublic", UNSET)

        is_not_public = d.pop("IsNotPublic", UNSET)

        is_public = d.pop("IsPublic", UNSET)

        is_auto_layout = d.pop("IsAutoLayout", UNSET)

        is_explicit_layout = d.pop("IsExplicitLayout", UNSET)

        is_layout_sequential = d.pop("IsLayoutSequential", UNSET)

        is_ansi_class = d.pop("IsAnsiClass", UNSET)

        is_auto_class = d.pop("IsAutoClass", UNSET)

        is_unicode_class = d.pop("IsUnicodeClass", UNSET)

        is_com_object = d.pop("IsCOMObject", UNSET)

        is_contextful = d.pop("IsContextful", UNSET)

        is_enum = d.pop("IsEnum", UNSET)

        is_marshal_by_ref = d.pop("IsMarshalByRef", UNSET)

        is_primitive = d.pop("IsPrimitive", UNSET)

        is_value_type = d.pop("IsValueType", UNSET)

        is_signature_type = d.pop("IsSignatureType", UNSET)

        is_security_critical = d.pop("IsSecurityCritical", UNSET)

        is_security_safe_critical = d.pop("IsSecuritySafeCritical", UNSET)

        is_security_transparent = d.pop("IsSecurityTransparent", UNSET)

        _struct_layout_attribute = d.pop("StructLayoutAttribute", UNSET)
        struct_layout_attribute: StructLayoutAttribute | Unset
        if isinstance(_struct_layout_attribute, Unset):
            struct_layout_attribute = UNSET
        else:
            struct_layout_attribute = StructLayoutAttribute.from_dict(_struct_layout_attribute)

        _type_initializer = d.pop("TypeInitializer", UNSET)
        type_initializer: ConstructorInfo | Unset
        if isinstance(_type_initializer, Unset):
            type_initializer = UNSET
        else:
            type_initializer = ConstructorInfo.from_dict(_type_initializer)

        _type_handle = d.pop("TypeHandle", UNSET)
        type_handle: RuntimeTypeHandle | Unset
        if isinstance(_type_handle, Unset):
            type_handle = UNSET
        else:
            type_handle = RuntimeTypeHandle.from_dict(_type_handle)

        _guid = d.pop("GUID", UNSET)
        guid: UUID | Unset
        if isinstance(_guid, Unset):
            guid = UNSET
        else:
            guid = UUID(_guid)

        _base_type = d.pop("BaseType", UNSET)
        base_type: Type | Unset
        if isinstance(_base_type, Unset):
            base_type = UNSET
        else:
            base_type = Type.from_dict(_base_type)

        is_serializable = d.pop("IsSerializable", UNSET)

        contains_generic_parameters = d.pop("ContainsGenericParameters", UNSET)

        is_visible = d.pop("IsVisible", UNSET)

        def _parse_generic_type_parameters(data: object) -> list[Type] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                generic_type_parameters_type_0 = []
                _generic_type_parameters_type_0 = data
                for generic_type_parameters_type_0_item_data in _generic_type_parameters_type_0:
                    generic_type_parameters_type_0_item = Type.from_dict(generic_type_parameters_type_0_item_data)

                    generic_type_parameters_type_0.append(generic_type_parameters_type_0_item)

                return generic_type_parameters_type_0
            except:  # noqa: E722
                pass
            return cast(list[Type] | None | Unset, data)

        generic_type_parameters = _parse_generic_type_parameters(d.pop("GenericTypeParameters", UNSET))

        def _parse_declared_constructors(data: object) -> list[ConstructorInfo] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                declared_constructors_type_0 = []
                _declared_constructors_type_0 = data
                for declared_constructors_type_0_item_data in _declared_constructors_type_0:
                    declared_constructors_type_0_item = ConstructorInfo.from_dict(
                        declared_constructors_type_0_item_data
                    )

                    declared_constructors_type_0.append(declared_constructors_type_0_item)

                return declared_constructors_type_0
            except:  # noqa: E722
                pass
            return cast(list[ConstructorInfo] | None | Unset, data)

        declared_constructors = _parse_declared_constructors(d.pop("DeclaredConstructors", UNSET))

        def _parse_declared_events(data: object) -> list[EventInfo] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                declared_events_type_0 = []
                _declared_events_type_0 = data
                for declared_events_type_0_item_data in _declared_events_type_0:
                    declared_events_type_0_item = EventInfo.from_dict(declared_events_type_0_item_data)

                    declared_events_type_0.append(declared_events_type_0_item)

                return declared_events_type_0
            except:  # noqa: E722
                pass
            return cast(list[EventInfo] | None | Unset, data)

        declared_events = _parse_declared_events(d.pop("DeclaredEvents", UNSET))

        def _parse_declared_fields(data: object) -> list[FieldInfo] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                declared_fields_type_0 = []
                _declared_fields_type_0 = data
                for declared_fields_type_0_item_data in _declared_fields_type_0:
                    declared_fields_type_0_item = FieldInfo.from_dict(declared_fields_type_0_item_data)

                    declared_fields_type_0.append(declared_fields_type_0_item)

                return declared_fields_type_0
            except:  # noqa: E722
                pass
            return cast(list[FieldInfo] | None | Unset, data)

        declared_fields = _parse_declared_fields(d.pop("DeclaredFields", UNSET))

        def _parse_declared_members(data: object) -> list[MemberInfo] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                declared_members_type_0 = []
                _declared_members_type_0 = data
                for declared_members_type_0_item_data in _declared_members_type_0:
                    declared_members_type_0_item = MemberInfo.from_dict(declared_members_type_0_item_data)

                    declared_members_type_0.append(declared_members_type_0_item)

                return declared_members_type_0
            except:  # noqa: E722
                pass
            return cast(list[MemberInfo] | None | Unset, data)

        declared_members = _parse_declared_members(d.pop("DeclaredMembers", UNSET))

        def _parse_declared_methods(data: object) -> list[MethodInfo] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                declared_methods_type_0 = []
                _declared_methods_type_0 = data
                for declared_methods_type_0_item_data in _declared_methods_type_0:
                    declared_methods_type_0_item = MethodInfo.from_dict(declared_methods_type_0_item_data)

                    declared_methods_type_0.append(declared_methods_type_0_item)

                return declared_methods_type_0
            except:  # noqa: E722
                pass
            return cast(list[MethodInfo] | None | Unset, data)

        declared_methods = _parse_declared_methods(d.pop("DeclaredMethods", UNSET))

        def _parse_declared_nested_types(data: object) -> list[TypeInfo] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                declared_nested_types_type_0 = []
                _declared_nested_types_type_0 = data
                for declared_nested_types_type_0_item_data in _declared_nested_types_type_0:
                    declared_nested_types_type_0_item = TypeInfo.from_dict(declared_nested_types_type_0_item_data)

                    declared_nested_types_type_0.append(declared_nested_types_type_0_item)

                return declared_nested_types_type_0
            except:  # noqa: E722
                pass
            return cast(list[TypeInfo] | None | Unset, data)

        declared_nested_types = _parse_declared_nested_types(d.pop("DeclaredNestedTypes", UNSET))

        def _parse_declared_properties(data: object) -> list[PropertyInfo] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                declared_properties_type_0 = []
                _declared_properties_type_0 = data
                for declared_properties_type_0_item_data in _declared_properties_type_0:
                    declared_properties_type_0_item = PropertyInfo.from_dict(declared_properties_type_0_item_data)

                    declared_properties_type_0.append(declared_properties_type_0_item)

                return declared_properties_type_0
            except:  # noqa: E722
                pass
            return cast(list[PropertyInfo] | None | Unset, data)

        declared_properties = _parse_declared_properties(d.pop("DeclaredProperties", UNSET))

        def _parse_implemented_interfaces(data: object) -> list[Type] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                implemented_interfaces_type_0 = []
                _implemented_interfaces_type_0 = data
                for implemented_interfaces_type_0_item_data in _implemented_interfaces_type_0:
                    implemented_interfaces_type_0_item = Type.from_dict(implemented_interfaces_type_0_item_data)

                    implemented_interfaces_type_0.append(implemented_interfaces_type_0_item)

                return implemented_interfaces_type_0
            except:  # noqa: E722
                pass
            return cast(list[Type] | None | Unset, data)

        implemented_interfaces = _parse_implemented_interfaces(d.pop("ImplementedInterfaces", UNSET))

        type_info = cls(
            name=name,
            custom_attributes=custom_attributes,
            is_collectible=is_collectible,
            metadata_token=metadata_token,
            is_interface=is_interface,
            member_type=member_type,
            namespace=namespace,
            assembly_qualified_name=assembly_qualified_name,
            full_name=full_name,
            assembly=assembly,
            module=module,
            is_nested=is_nested,
            declaring_type=declaring_type,
            declaring_method=declaring_method,
            reflected_type=reflected_type,
            underlying_system_type=underlying_system_type,
            is_type_definition=is_type_definition,
            is_array=is_array,
            is_by_ref=is_by_ref,
            is_pointer=is_pointer,
            is_constructed_generic_type=is_constructed_generic_type,
            is_generic_parameter=is_generic_parameter,
            is_generic_type_parameter=is_generic_type_parameter,
            is_generic_method_parameter=is_generic_method_parameter,
            is_generic_type=is_generic_type,
            is_generic_type_definition=is_generic_type_definition,
            is_sz_array=is_sz_array,
            is_variable_bound_array=is_variable_bound_array,
            is_by_ref_like=is_by_ref_like,
            is_function_pointer=is_function_pointer,
            is_unmanaged_function_pointer=is_unmanaged_function_pointer,
            has_element_type=has_element_type,
            generic_type_arguments=generic_type_arguments,
            generic_parameter_position=generic_parameter_position,
            generic_parameter_attributes=generic_parameter_attributes,
            attributes=attributes,
            is_abstract=is_abstract,
            is_import=is_import,
            is_sealed=is_sealed,
            is_special_name=is_special_name,
            is_class=is_class,
            is_nested_assembly=is_nested_assembly,
            is_nested_fam_and_assem=is_nested_fam_and_assem,
            is_nested_family=is_nested_family,
            is_nested_fam_or_assem=is_nested_fam_or_assem,
            is_nested_private=is_nested_private,
            is_nested_public=is_nested_public,
            is_not_public=is_not_public,
            is_public=is_public,
            is_auto_layout=is_auto_layout,
            is_explicit_layout=is_explicit_layout,
            is_layout_sequential=is_layout_sequential,
            is_ansi_class=is_ansi_class,
            is_auto_class=is_auto_class,
            is_unicode_class=is_unicode_class,
            is_com_object=is_com_object,
            is_contextful=is_contextful,
            is_enum=is_enum,
            is_marshal_by_ref=is_marshal_by_ref,
            is_primitive=is_primitive,
            is_value_type=is_value_type,
            is_signature_type=is_signature_type,
            is_security_critical=is_security_critical,
            is_security_safe_critical=is_security_safe_critical,
            is_security_transparent=is_security_transparent,
            struct_layout_attribute=struct_layout_attribute,
            type_initializer=type_initializer,
            type_handle=type_handle,
            guid=guid,
            base_type=base_type,
            is_serializable=is_serializable,
            contains_generic_parameters=contains_generic_parameters,
            is_visible=is_visible,
            generic_type_parameters=generic_type_parameters,
            declared_constructors=declared_constructors,
            declared_events=declared_events,
            declared_fields=declared_fields,
            declared_members=declared_members,
            declared_methods=declared_methods,
            declared_nested_types=declared_nested_types,
            declared_properties=declared_properties,
            implemented_interfaces=implemented_interfaces,
        )

        return type_info

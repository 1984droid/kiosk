from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.security_rule_set import SecurityRuleSet
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_attribute_data import CustomAttributeData
    from ..models.method_info import MethodInfo
    from ..models.module import Module
    from ..models.type_ import Type
    from ..models.type_info import TypeInfo


T = TypeVar("T", bound="Assembly")


@_attrs_define
class Assembly:
    defined_types: list[TypeInfo] | None | Unset = UNSET
    exported_types: list[Type] | None | Unset = UNSET
    code_base: None | str | Unset = UNSET
    entry_point: MethodInfo | Unset = UNSET
    full_name: None | str | Unset = UNSET
    image_runtime_version: None | str | Unset = UNSET
    is_dynamic: bool | Unset = UNSET
    location: None | str | Unset = UNSET
    reflection_only: bool | Unset = UNSET
    is_collectible: bool | Unset = UNSET
    is_fully_trusted: bool | Unset = UNSET
    custom_attributes: list[CustomAttributeData] | None | Unset = UNSET
    escaped_code_base: None | str | Unset = UNSET
    manifest_module: Module | Unset = UNSET
    modules: list[Module] | None | Unset = UNSET
    global_assembly_cache: bool | Unset = UNSET
    host_context: int | Unset = UNSET
    security_rule_set: SecurityRuleSet | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        defined_types: list[dict[str, Any]] | None | Unset
        if isinstance(self.defined_types, Unset):
            defined_types = UNSET
        elif isinstance(self.defined_types, list):
            defined_types = []
            for defined_types_type_0_item_data in self.defined_types:
                defined_types_type_0_item = defined_types_type_0_item_data.to_dict()
                defined_types.append(defined_types_type_0_item)

        else:
            defined_types = self.defined_types

        exported_types: list[dict[str, Any]] | None | Unset
        if isinstance(self.exported_types, Unset):
            exported_types = UNSET
        elif isinstance(self.exported_types, list):
            exported_types = []
            for exported_types_type_0_item_data in self.exported_types:
                exported_types_type_0_item = exported_types_type_0_item_data.to_dict()
                exported_types.append(exported_types_type_0_item)

        else:
            exported_types = self.exported_types

        code_base: None | str | Unset
        if isinstance(self.code_base, Unset):
            code_base = UNSET
        else:
            code_base = self.code_base

        entry_point: dict[str, Any] | Unset = UNSET
        if not isinstance(self.entry_point, Unset):
            entry_point = self.entry_point.to_dict()

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        image_runtime_version: None | str | Unset
        if isinstance(self.image_runtime_version, Unset):
            image_runtime_version = UNSET
        else:
            image_runtime_version = self.image_runtime_version

        is_dynamic = self.is_dynamic

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        reflection_only = self.reflection_only

        is_collectible = self.is_collectible

        is_fully_trusted = self.is_fully_trusted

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

        escaped_code_base: None | str | Unset
        if isinstance(self.escaped_code_base, Unset):
            escaped_code_base = UNSET
        else:
            escaped_code_base = self.escaped_code_base

        manifest_module: dict[str, Any] | Unset = UNSET
        if not isinstance(self.manifest_module, Unset):
            manifest_module = self.manifest_module.to_dict()

        modules: list[dict[str, Any]] | None | Unset
        if isinstance(self.modules, Unset):
            modules = UNSET
        elif isinstance(self.modules, list):
            modules = []
            for modules_type_0_item_data in self.modules:
                modules_type_0_item = modules_type_0_item_data.to_dict()
                modules.append(modules_type_0_item)

        else:
            modules = self.modules

        global_assembly_cache = self.global_assembly_cache

        host_context = self.host_context

        security_rule_set: str | Unset = UNSET
        if not isinstance(self.security_rule_set, Unset):
            security_rule_set = self.security_rule_set.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if defined_types is not UNSET:
            field_dict["DefinedTypes"] = defined_types
        if exported_types is not UNSET:
            field_dict["ExportedTypes"] = exported_types
        if code_base is not UNSET:
            field_dict["CodeBase"] = code_base
        if entry_point is not UNSET:
            field_dict["EntryPoint"] = entry_point
        if full_name is not UNSET:
            field_dict["FullName"] = full_name
        if image_runtime_version is not UNSET:
            field_dict["ImageRuntimeVersion"] = image_runtime_version
        if is_dynamic is not UNSET:
            field_dict["IsDynamic"] = is_dynamic
        if location is not UNSET:
            field_dict["Location"] = location
        if reflection_only is not UNSET:
            field_dict["ReflectionOnly"] = reflection_only
        if is_collectible is not UNSET:
            field_dict["IsCollectible"] = is_collectible
        if is_fully_trusted is not UNSET:
            field_dict["IsFullyTrusted"] = is_fully_trusted
        if custom_attributes is not UNSET:
            field_dict["CustomAttributes"] = custom_attributes
        if escaped_code_base is not UNSET:
            field_dict["EscapedCodeBase"] = escaped_code_base
        if manifest_module is not UNSET:
            field_dict["ManifestModule"] = manifest_module
        if modules is not UNSET:
            field_dict["Modules"] = modules
        if global_assembly_cache is not UNSET:
            field_dict["GlobalAssemblyCache"] = global_assembly_cache
        if host_context is not UNSET:
            field_dict["HostContext"] = host_context
        if security_rule_set is not UNSET:
            field_dict["SecurityRuleSet"] = security_rule_set

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_attribute_data import CustomAttributeData
        from ..models.method_info import MethodInfo
        from ..models.module import Module
        from ..models.type_ import Type
        from ..models.type_info import TypeInfo

        d = dict(src_dict)

        def _parse_defined_types(data: object) -> list[TypeInfo] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                defined_types_type_0 = []
                _defined_types_type_0 = data
                for defined_types_type_0_item_data in _defined_types_type_0:
                    defined_types_type_0_item = TypeInfo.from_dict(defined_types_type_0_item_data)

                    defined_types_type_0.append(defined_types_type_0_item)

                return defined_types_type_0
            except:  # noqa: E722
                pass
            return cast(list[TypeInfo] | None | Unset, data)

        defined_types = _parse_defined_types(d.pop("DefinedTypes", UNSET))

        def _parse_exported_types(data: object) -> list[Type] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exported_types_type_0 = []
                _exported_types_type_0 = data
                for exported_types_type_0_item_data in _exported_types_type_0:
                    exported_types_type_0_item = Type.from_dict(exported_types_type_0_item_data)

                    exported_types_type_0.append(exported_types_type_0_item)

                return exported_types_type_0
            except:  # noqa: E722
                pass
            return cast(list[Type] | None | Unset, data)

        exported_types = _parse_exported_types(d.pop("ExportedTypes", UNSET))

        def _parse_code_base(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code_base = _parse_code_base(d.pop("CodeBase", UNSET))

        _entry_point = d.pop("EntryPoint", UNSET)
        entry_point: MethodInfo | Unset
        if isinstance(_entry_point, Unset):
            entry_point = UNSET
        else:
            entry_point = MethodInfo.from_dict(_entry_point)

        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("FullName", UNSET))

        def _parse_image_runtime_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_runtime_version = _parse_image_runtime_version(d.pop("ImageRuntimeVersion", UNSET))

        is_dynamic = d.pop("IsDynamic", UNSET)

        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("Location", UNSET))

        reflection_only = d.pop("ReflectionOnly", UNSET)

        is_collectible = d.pop("IsCollectible", UNSET)

        is_fully_trusted = d.pop("IsFullyTrusted", UNSET)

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

        def _parse_escaped_code_base(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        escaped_code_base = _parse_escaped_code_base(d.pop("EscapedCodeBase", UNSET))

        _manifest_module = d.pop("ManifestModule", UNSET)
        manifest_module: Module | Unset
        if isinstance(_manifest_module, Unset):
            manifest_module = UNSET
        else:
            manifest_module = Module.from_dict(_manifest_module)

        def _parse_modules(data: object) -> list[Module] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                modules_type_0 = []
                _modules_type_0 = data
                for modules_type_0_item_data in _modules_type_0:
                    modules_type_0_item = Module.from_dict(modules_type_0_item_data)

                    modules_type_0.append(modules_type_0_item)

                return modules_type_0
            except:  # noqa: E722
                pass
            return cast(list[Module] | None | Unset, data)

        modules = _parse_modules(d.pop("Modules", UNSET))

        global_assembly_cache = d.pop("GlobalAssemblyCache", UNSET)

        host_context = d.pop("HostContext", UNSET)

        _security_rule_set = d.pop("SecurityRuleSet", UNSET)
        security_rule_set: SecurityRuleSet | Unset
        if isinstance(_security_rule_set, Unset):
            security_rule_set = UNSET
        else:
            security_rule_set = SecurityRuleSet(_security_rule_set)

        assembly = cls(
            defined_types=defined_types,
            exported_types=exported_types,
            code_base=code_base,
            entry_point=entry_point,
            full_name=full_name,
            image_runtime_version=image_runtime_version,
            is_dynamic=is_dynamic,
            location=location,
            reflection_only=reflection_only,
            is_collectible=is_collectible,
            is_fully_trusted=is_fully_trusted,
            custom_attributes=custom_attributes,
            escaped_code_base=escaped_code_base,
            manifest_module=manifest_module,
            modules=modules,
            global_assembly_cache=global_assembly_cache,
            host_context=host_context,
            security_rule_set=security_rule_set,
        )

        return assembly

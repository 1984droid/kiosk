from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.assembly import Assembly
    from ..models.custom_attribute_data import CustomAttributeData
    from ..models.module_handle import ModuleHandle


T = TypeVar("T", bound="Module")


@_attrs_define
class Module:
    assembly: Assembly | Unset = UNSET
    fully_qualified_name: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    md_stream_version: int | Unset = UNSET
    module_version_id: UUID | Unset = UNSET
    scope_name: None | str | Unset = UNSET
    module_handle: ModuleHandle | Unset = UNSET
    custom_attributes: list[CustomAttributeData] | None | Unset = UNSET
    metadata_token: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        assembly: dict[str, Any] | Unset = UNSET
        if not isinstance(self.assembly, Unset):
            assembly = self.assembly.to_dict()

        fully_qualified_name: None | str | Unset
        if isinstance(self.fully_qualified_name, Unset):
            fully_qualified_name = UNSET
        else:
            fully_qualified_name = self.fully_qualified_name

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        md_stream_version = self.md_stream_version

        module_version_id: str | Unset = UNSET
        if not isinstance(self.module_version_id, Unset):
            module_version_id = str(self.module_version_id)

        scope_name: None | str | Unset
        if isinstance(self.scope_name, Unset):
            scope_name = UNSET
        else:
            scope_name = self.scope_name

        module_handle: dict[str, Any] | Unset = UNSET
        if not isinstance(self.module_handle, Unset):
            module_handle = self.module_handle.to_dict()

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
        if assembly is not UNSET:
            field_dict["Assembly"] = assembly
        if fully_qualified_name is not UNSET:
            field_dict["FullyQualifiedName"] = fully_qualified_name
        if name is not UNSET:
            field_dict["Name"] = name
        if md_stream_version is not UNSET:
            field_dict["MDStreamVersion"] = md_stream_version
        if module_version_id is not UNSET:
            field_dict["ModuleVersionId"] = module_version_id
        if scope_name is not UNSET:
            field_dict["ScopeName"] = scope_name
        if module_handle is not UNSET:
            field_dict["ModuleHandle"] = module_handle
        if custom_attributes is not UNSET:
            field_dict["CustomAttributes"] = custom_attributes
        if metadata_token is not UNSET:
            field_dict["MetadataToken"] = metadata_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.assembly import Assembly
        from ..models.custom_attribute_data import CustomAttributeData
        from ..models.module_handle import ModuleHandle

        d = dict(src_dict)
        _assembly = d.pop("Assembly", UNSET)
        assembly: Assembly | Unset
        if isinstance(_assembly, Unset):
            assembly = UNSET
        else:
            assembly = Assembly.from_dict(_assembly)

        def _parse_fully_qualified_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fully_qualified_name = _parse_fully_qualified_name(d.pop("FullyQualifiedName", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        md_stream_version = d.pop("MDStreamVersion", UNSET)

        _module_version_id = d.pop("ModuleVersionId", UNSET)
        module_version_id: UUID | Unset
        if isinstance(_module_version_id, Unset):
            module_version_id = UNSET
        else:
            module_version_id = UUID(_module_version_id)

        def _parse_scope_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scope_name = _parse_scope_name(d.pop("ScopeName", UNSET))

        _module_handle = d.pop("ModuleHandle", UNSET)
        module_handle: ModuleHandle | Unset
        if isinstance(_module_handle, Unset):
            module_handle = UNSET
        else:
            module_handle = ModuleHandle.from_dict(_module_handle)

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

        module = cls(
            assembly=assembly,
            fully_qualified_name=fully_qualified_name,
            name=name,
            md_stream_version=md_stream_version,
            module_version_id=module_version_id,
            scope_name=scope_name,
            module_handle=module_handle,
            custom_attributes=custom_attributes,
            metadata_token=metadata_token,
        )

        return module

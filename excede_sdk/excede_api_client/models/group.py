from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.azure_resource import AzureResource


T = TypeVar("T", bound="Group")


@_attrs_define
class Group:
    id: UUID | Unset = UNSET
    name: None | str | Unset = UNSET
    is_read_only: bool | None | Unset = UNSET
    is_on_dedicated_capacity: bool | None | Unset = UNSET
    capacity_id: None | Unset | UUID = UNSET
    dataflow_storage_id: None | Unset | UUID = UNSET
    default_dataset_storage_format: None | str | Unset = UNSET
    log_analytics_workspace: AzureResource | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        is_read_only: bool | None | Unset
        if isinstance(self.is_read_only, Unset):
            is_read_only = UNSET
        else:
            is_read_only = self.is_read_only

        is_on_dedicated_capacity: bool | None | Unset
        if isinstance(self.is_on_dedicated_capacity, Unset):
            is_on_dedicated_capacity = UNSET
        else:
            is_on_dedicated_capacity = self.is_on_dedicated_capacity

        capacity_id: None | str | Unset
        if isinstance(self.capacity_id, Unset):
            capacity_id = UNSET
        elif isinstance(self.capacity_id, UUID):
            capacity_id = str(self.capacity_id)
        else:
            capacity_id = self.capacity_id

        dataflow_storage_id: None | str | Unset
        if isinstance(self.dataflow_storage_id, Unset):
            dataflow_storage_id = UNSET
        elif isinstance(self.dataflow_storage_id, UUID):
            dataflow_storage_id = str(self.dataflow_storage_id)
        else:
            dataflow_storage_id = self.dataflow_storage_id

        default_dataset_storage_format: None | str | Unset
        if isinstance(self.default_dataset_storage_format, Unset):
            default_dataset_storage_format = UNSET
        else:
            default_dataset_storage_format = self.default_dataset_storage_format

        log_analytics_workspace: dict[str, Any] | Unset = UNSET
        if not isinstance(self.log_analytics_workspace, Unset):
            log_analytics_workspace = self.log_analytics_workspace.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if name is not UNSET:
            field_dict["Name"] = name
        if is_read_only is not UNSET:
            field_dict["IsReadOnly"] = is_read_only
        if is_on_dedicated_capacity is not UNSET:
            field_dict["IsOnDedicatedCapacity"] = is_on_dedicated_capacity
        if capacity_id is not UNSET:
            field_dict["CapacityId"] = capacity_id
        if dataflow_storage_id is not UNSET:
            field_dict["DataflowStorageId"] = dataflow_storage_id
        if default_dataset_storage_format is not UNSET:
            field_dict["DefaultDatasetStorageFormat"] = default_dataset_storage_format
        if log_analytics_workspace is not UNSET:
            field_dict["LogAnalyticsWorkspace"] = log_analytics_workspace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.azure_resource import AzureResource

        d = dict(src_dict)
        _id = d.pop("Id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_is_read_only(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_read_only = _parse_is_read_only(d.pop("IsReadOnly", UNSET))

        def _parse_is_on_dedicated_capacity(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_on_dedicated_capacity = _parse_is_on_dedicated_capacity(d.pop("IsOnDedicatedCapacity", UNSET))

        def _parse_capacity_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                capacity_id_type_0 = UUID(data)

                return capacity_id_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | UUID, data)

        capacity_id = _parse_capacity_id(d.pop("CapacityId", UNSET))

        def _parse_dataflow_storage_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                dataflow_storage_id_type_0 = UUID(data)

                return dataflow_storage_id_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | UUID, data)

        dataflow_storage_id = _parse_dataflow_storage_id(d.pop("DataflowStorageId", UNSET))

        def _parse_default_dataset_storage_format(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_dataset_storage_format = _parse_default_dataset_storage_format(
            d.pop("DefaultDatasetStorageFormat", UNSET)
        )

        _log_analytics_workspace = d.pop("LogAnalyticsWorkspace", UNSET)
        log_analytics_workspace: AzureResource | Unset
        if isinstance(_log_analytics_workspace, Unset):
            log_analytics_workspace = UNSET
        else:
            log_analytics_workspace = AzureResource.from_dict(_log_analytics_workspace)

        group = cls(
            id=id,
            name=name,
            is_read_only=is_read_only,
            is_on_dedicated_capacity=is_on_dedicated_capacity,
            capacity_id=capacity_id,
            dataflow_storage_id=dataflow_storage_id,
            default_dataset_storage_format=default_dataset_storage_format,
            log_analytics_workspace=log_analytics_workspace,
        )

        return group

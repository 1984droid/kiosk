from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PowerBiPermissionsChecklistItem")


@_attrs_define
class PowerBiPermissionsChecklistItem:
    name: None | str | Unset = UNSET
    status: bool | Unset = UNSET
    inactive: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        status = self.status

        inactive = self.inactive

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["Name"] = name
        if status is not UNSET:
            field_dict["Status"] = status
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        status = d.pop("Status", UNSET)

        inactive = d.pop("Inactive", UNSET)

        power_bi_permissions_checklist_item = cls(
            name=name,
            status=status,
            inactive=inactive,
        )

        return power_bi_permissions_checklist_item

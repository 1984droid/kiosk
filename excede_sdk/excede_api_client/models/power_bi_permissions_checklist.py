from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.power_bi_permissions_checklist_group import PowerBiPermissionsChecklistGroup


T = TypeVar("T", bound="PowerBiPermissionsChecklist")


@_attrs_define
class PowerBiPermissionsChecklist:
    name: None | str | Unset = UNSET
    groups: list[PowerBiPermissionsChecklistGroup] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.groups, Unset):
            groups = UNSET
        elif isinstance(self.groups, list):
            groups = []
            for groups_type_0_item_data in self.groups:
                groups_type_0_item = groups_type_0_item_data.to_dict()
                groups.append(groups_type_0_item)

        else:
            groups = self.groups

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["Name"] = name
        if groups is not UNSET:
            field_dict["Groups"] = groups

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.power_bi_permissions_checklist_group import PowerBiPermissionsChecklistGroup

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_groups(data: object) -> list[PowerBiPermissionsChecklistGroup] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                groups_type_0 = []
                _groups_type_0 = data
                for groups_type_0_item_data in _groups_type_0:
                    groups_type_0_item = PowerBiPermissionsChecklistGroup.from_dict(groups_type_0_item_data)

                    groups_type_0.append(groups_type_0_item)

                return groups_type_0
            except:  # noqa: E722
                pass
            return cast(list[PowerBiPermissionsChecklistGroup] | None | Unset, data)

        groups = _parse_groups(d.pop("Groups", UNSET))

        power_bi_permissions_checklist = cls(
            name=name,
            groups=groups,
        )

        return power_bi_permissions_checklist

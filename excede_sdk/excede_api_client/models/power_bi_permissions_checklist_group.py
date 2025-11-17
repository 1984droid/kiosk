from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.power_bi_permissions_checklist_item import PowerBiPermissionsChecklistItem


T = TypeVar("T", bound="PowerBiPermissionsChecklistGroup")


@_attrs_define
class PowerBiPermissionsChecklistGroup:
    header: None | str | Unset = UNSET
    items: list[PowerBiPermissionsChecklistItem] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        header: None | str | Unset
        if isinstance(self.header, Unset):
            header = UNSET
        else:
            header = self.header

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if header is not UNSET:
            field_dict["Header"] = header
        if items is not UNSET:
            field_dict["Items"] = items

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.power_bi_permissions_checklist_item import PowerBiPermissionsChecklistItem

        d = dict(src_dict)

        def _parse_header(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        header = _parse_header(d.pop("Header", UNSET))

        def _parse_items(data: object) -> list[PowerBiPermissionsChecklistItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = PowerBiPermissionsChecklistItem.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except:  # noqa: E722
                pass
            return cast(list[PowerBiPermissionsChecklistItem] | None | Unset, data)

        items = _parse_items(d.pop("Items", UNSET))

        power_bi_permissions_checklist_group = cls(
            header=header,
            items=items,
        )

        return power_bi_permissions_checklist_group

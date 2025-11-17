from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_permission_detail import ApplicationPermissionDetail


T = TypeVar("T", bound="ApplicationPermissionDetailDbSearchResult")


@_attrs_define
class ApplicationPermissionDetailDbSearchResult:
    total_items: int | Unset = UNSET
    items: list[ApplicationPermissionDetail] | None | Unset = UNSET
    limit: int | Unset = UNSET
    skip: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        total_items = self.total_items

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

        limit = self.limit

        skip = self.skip

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if total_items is not UNSET:
            field_dict["TotalItems"] = total_items
        if items is not UNSET:
            field_dict["Items"] = items
        if limit is not UNSET:
            field_dict["Limit"] = limit
        if skip is not UNSET:
            field_dict["Skip"] = skip

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.application_permission_detail import ApplicationPermissionDetail

        d = dict(src_dict)
        total_items = d.pop("TotalItems", UNSET)

        def _parse_items(data: object) -> list[ApplicationPermissionDetail] | None | Unset:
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
                    items_type_0_item = ApplicationPermissionDetail.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except:  # noqa: E722
                pass
            return cast(list[ApplicationPermissionDetail] | None | Unset, data)

        items = _parse_items(d.pop("Items", UNSET))

        limit = d.pop("Limit", UNSET)

        skip = d.pop("Skip", UNSET)

        application_permission_detail_db_search_result = cls(
            total_items=total_items,
            items=items,
            limit=limit,
            skip=skip,
        )

        return application_permission_detail_db_search_result

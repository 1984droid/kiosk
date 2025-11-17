from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DbSearchCriteria")


@_attrs_define
class DbSearchCriteria:
    where: None | str | Unset = UNSET
    includes: list[str] | None | Unset = UNSET
    order_by: None | str | Unset = UNSET
    limit: int | Unset = UNSET
    skip: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        where: None | str | Unset
        if isinstance(self.where, Unset):
            where = UNSET
        else:
            where = self.where

        includes: list[str] | None | Unset
        if isinstance(self.includes, Unset):
            includes = UNSET
        elif isinstance(self.includes, list):
            includes = self.includes

        else:
            includes = self.includes

        order_by: None | str | Unset
        if isinstance(self.order_by, Unset):
            order_by = UNSET
        else:
            order_by = self.order_by

        limit = self.limit

        skip = self.skip

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if where is not UNSET:
            field_dict["Where"] = where
        if includes is not UNSET:
            field_dict["Includes"] = includes
        if order_by is not UNSET:
            field_dict["OrderBy"] = order_by
        if limit is not UNSET:
            field_dict["Limit"] = limit
        if skip is not UNSET:
            field_dict["Skip"] = skip

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_where(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        where = _parse_where(d.pop("Where", UNSET))

        def _parse_includes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                includes_type_0 = cast(list[str], data)

                return includes_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        includes = _parse_includes(d.pop("Includes", UNSET))

        def _parse_order_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_by = _parse_order_by(d.pop("OrderBy", UNSET))

        limit = d.pop("Limit", UNSET)

        skip = d.pop("Skip", UNSET)

        db_search_criteria = cls(
            where=where,
            includes=includes,
            order_by=order_by,
            limit=limit,
            skip=skip,
        )

        return db_search_criteria

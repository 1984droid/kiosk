from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.db_search_criteria import DbSearchCriteria


T = TypeVar("T", bound="ClosedServiceOrderRequest")


@_attrs_define
class ClosedServiceOrderRequest:
    date_start: datetime.datetime | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    search_criteria: DbSearchCriteria | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        search_criteria: dict[str, Any] | Unset = UNSET
        if not isinstance(self.search_criteria, Unset):
            search_criteria = self.search_criteria.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if search_criteria is not UNSET:
            field_dict["SearchCriteria"] = search_criteria

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.db_search_criteria import DbSearchCriteria

        d = dict(src_dict)
        _date_start = d.pop("DateStart", UNSET)
        date_start: datetime.datetime | Unset
        if isinstance(_date_start, Unset):
            date_start = UNSET
        else:
            date_start = isoparse(_date_start)

        _date_end = d.pop("DateEnd", UNSET)
        date_end: datetime.datetime | Unset
        if isinstance(_date_end, Unset):
            date_end = UNSET
        else:
            date_end = isoparse(_date_end)

        _search_criteria = d.pop("SearchCriteria", UNSET)
        search_criteria: DbSearchCriteria | Unset
        if isinstance(_search_criteria, Unset):
            search_criteria = UNSET
        else:
            search_criteria = DbSearchCriteria.from_dict(_search_criteria)

        closed_service_order_request = cls(
            date_start=date_start,
            date_end=date_end,
            search_criteria=search_criteria,
        )

        return closed_service_order_request

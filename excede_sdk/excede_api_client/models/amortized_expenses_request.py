from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.db_search_criteria import DbSearchCriteria


T = TypeVar("T", bound="AmortizedExpensesRequest")


@_attrs_define
class AmortizedExpensesRequest:
    date_post: datetime.datetime | None | Unset = UNSET
    search_criteria: DbSearchCriteria | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date_post: None | str | Unset
        if isinstance(self.date_post, Unset):
            date_post = UNSET
        elif isinstance(self.date_post, datetime.datetime):
            date_post = self.date_post.isoformat()
        else:
            date_post = self.date_post

        search_criteria: dict[str, Any] | Unset = UNSET
        if not isinstance(self.search_criteria, Unset):
            search_criteria = self.search_criteria.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if date_post is not UNSET:
            field_dict["DatePost"] = date_post
        if search_criteria is not UNSET:
            field_dict["SearchCriteria"] = search_criteria

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.db_search_criteria import DbSearchCriteria

        d = dict(src_dict)

        def _parse_date_post(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_post_type_0 = isoparse(data)

                return date_post_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_post = _parse_date_post(d.pop("DatePost", UNSET))

        _search_criteria = d.pop("SearchCriteria", UNSET)
        search_criteria: DbSearchCriteria | Unset
        if isinstance(_search_criteria, Unset):
            search_criteria = UNSET
        else:
            search_criteria = DbSearchCriteria.from_dict(_search_criteria)

        amortized_expenses_request = cls(
            date_post=date_post,
            search_criteria=search_criteria,
        )

        return amortized_expenses_request

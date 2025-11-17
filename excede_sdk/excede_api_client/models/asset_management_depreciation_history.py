from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AssetManagementDepreciationHistory")


@_attrs_define
class AssetManagementDepreciationHistory:
    history_des: None | str | Unset = UNSET
    date_post: datetime.datetime | Unset = UNSET
    amt_dep: float | Unset = UNSET
    accum_dep: float | Unset = UNSET
    book_value: float | Unset = UNSET
    je_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        history_des: None | str | Unset
        if isinstance(self.history_des, Unset):
            history_des = UNSET
        else:
            history_des = self.history_des

        date_post: str | Unset = UNSET
        if not isinstance(self.date_post, Unset):
            date_post = self.date_post.isoformat()

        amt_dep = self.amt_dep

        accum_dep = self.accum_dep

        book_value = self.book_value

        je_id: int | None | Unset
        if isinstance(self.je_id, Unset):
            je_id = UNSET
        else:
            je_id = self.je_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if history_des is not UNSET:
            field_dict["HistoryDes"] = history_des
        if date_post is not UNSET:
            field_dict["DatePost"] = date_post
        if amt_dep is not UNSET:
            field_dict["AmtDep"] = amt_dep
        if accum_dep is not UNSET:
            field_dict["AccumDep"] = accum_dep
        if book_value is not UNSET:
            field_dict["BookValue"] = book_value
        if je_id is not UNSET:
            field_dict["JeId"] = je_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_history_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        history_des = _parse_history_des(d.pop("HistoryDes", UNSET))

        _date_post = d.pop("DatePost", UNSET)
        date_post: datetime.datetime | Unset
        if isinstance(_date_post, Unset):
            date_post = UNSET
        else:
            date_post = isoparse(_date_post)

        amt_dep = d.pop("AmtDep", UNSET)

        accum_dep = d.pop("AccumDep", UNSET)

        book_value = d.pop("BookValue", UNSET)

        def _parse_je_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        je_id = _parse_je_id(d.pop("JeId", UNSET))

        asset_management_depreciation_history = cls(
            history_des=history_des,
            date_post=date_post,
            amt_dep=amt_dep,
            accum_dep=accum_dep,
            book_value=book_value,
            je_id=je_id,
        )

        return asset_management_depreciation_history

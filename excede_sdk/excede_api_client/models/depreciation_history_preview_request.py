from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="DepreciationHistoryPreviewRequest")


@_attrs_define
class DepreciationHistoryPreviewRequest:
    date_post: datetime.datetime | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    am_typ: int | Unset = UNSET
    cap_cost: float | Unset = UNSET
    residual: float | Unset = UNSET
    accum_depr: float | Unset = UNSET
    go_below_salvage: bool | Unset = UNSET
    date_start: datetime.datetime | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    decline_percent: int | None | Unset = UNSET
    is_last_day_of_month: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date_post: str | Unset = UNSET
        if not isinstance(self.date_post, Unset):
            date_post = self.date_post.isoformat()

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        am_typ = self.am_typ

        cap_cost = self.cap_cost

        residual = self.residual

        accum_depr = self.accum_depr

        go_below_salvage = self.go_below_salvage

        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        decline_percent: int | None | Unset
        if isinstance(self.decline_percent, Unset):
            decline_percent = UNSET
        else:
            decline_percent = self.decline_percent

        is_last_day_of_month = self.is_last_day_of_month

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if date_post is not UNSET:
            field_dict["DatePost"] = date_post
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if am_typ is not UNSET:
            field_dict["AmTyp"] = am_typ
        if cap_cost is not UNSET:
            field_dict["CapCost"] = cap_cost
        if residual is not UNSET:
            field_dict["Residual"] = residual
        if accum_depr is not UNSET:
            field_dict["AccumDepr"] = accum_depr
        if go_below_salvage is not UNSET:
            field_dict["GoBelowSalvage"] = go_below_salvage
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if decline_percent is not UNSET:
            field_dict["DeclinePercent"] = decline_percent
        if is_last_day_of_month is not UNSET:
            field_dict["IsLastDayOfMonth"] = is_last_day_of_month

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _date_post = d.pop("DatePost", UNSET)
        date_post: datetime.datetime | Unset
        if isinstance(_date_post, Unset):
            date_post = UNSET
        else:
            date_post = isoparse(_date_post)

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        am_typ = d.pop("AmTyp", UNSET)

        cap_cost = d.pop("CapCost", UNSET)

        residual = d.pop("Residual", UNSET)

        accum_depr = d.pop("AccumDepr", UNSET)

        go_below_salvage = d.pop("GoBelowSalvage", UNSET)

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

        def _parse_decline_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decline_percent = _parse_decline_percent(d.pop("DeclinePercent", UNSET))

        is_last_day_of_month = d.pop("IsLastDayOfMonth", UNSET)

        depreciation_history_preview_request = cls(
            date_post=date_post,
            unt_id=unt_id,
            am_typ=am_typ,
            cap_cost=cap_cost,
            residual=residual,
            accum_depr=accum_depr,
            go_below_salvage=go_below_salvage,
            date_start=date_start,
            date_end=date_end,
            decline_percent=decline_percent,
            is_last_day_of_month=is_last_day_of_month,
        )

        return depreciation_history_preview_request

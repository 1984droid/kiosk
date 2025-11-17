from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACFYRPRD")


@_attrs_define
class ACFYRPRD:
    corp_id: None | str | Unset = UNSET
    fyr_id: None | str | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    inactive: int | Unset = UNSET
    current_prd: int | Unset = UNSET
    closed: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        corp_id: None | str | Unset
        if isinstance(self.corp_id, Unset):
            corp_id = UNSET
        else:
            corp_id = self.corp_id

        fyr_id: None | str | Unset
        if isinstance(self.fyr_id, Unset):
            fyr_id = UNSET
        else:
            fyr_id = self.fyr_id

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        inactive = self.inactive

        current_prd = self.current_prd

        closed = self.closed

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if corp_id is not UNSET:
            field_dict["CorpId"] = corp_id
        if fyr_id is not UNSET:
            field_dict["FyrId"] = fyr_id
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if current_prd is not UNSET:
            field_dict["CurrentPrd"] = current_prd
        if closed is not UNSET:
            field_dict["Closed"] = closed
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_corp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_id = _parse_corp_id(d.pop("CorpId", UNSET))

        def _parse_fyr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fyr_id = _parse_fyr_id(d.pop("FyrId", UNSET))

        _date_end = d.pop("DateEnd", UNSET)
        date_end: datetime.datetime | Unset
        if isinstance(_date_end, Unset):
            date_end = UNSET
        else:
            date_end = isoparse(_date_end)

        inactive = d.pop("Inactive", UNSET)

        current_prd = d.pop("CurrentPrd", UNSET)

        closed = d.pop("Closed", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acfyrprd = cls(
            corp_id=corp_id,
            fyr_id=fyr_id,
            date_end=date_end,
            inactive=inactive,
            current_prd=current_prd,
            closed=closed,
            ts=ts,
        )

        return acfyrprd

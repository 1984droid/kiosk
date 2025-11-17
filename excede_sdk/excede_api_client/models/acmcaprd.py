from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACMCAPRD")


@_attrs_define
class ACMCAPRD:
    mca_id: None | str | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    amt_db: float | Unset = UNSET
    amt_cr: float | Unset = UNSET
    amt_db_closed: float | Unset = UNSET
    amt_cr_closed: float | Unset = UNSET
    amt_db_memo_posted: float | Unset = UNSET
    amt_cr_memo_posted: float | Unset = UNSET
    amt_bud: float | Unset = UNSET
    count_bud: int | Unset = UNSET
    count_db: int | Unset = UNSET
    count_cr: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        amt_db = self.amt_db

        amt_cr = self.amt_cr

        amt_db_closed = self.amt_db_closed

        amt_cr_closed = self.amt_cr_closed

        amt_db_memo_posted = self.amt_db_memo_posted

        amt_cr_memo_posted = self.amt_cr_memo_posted

        amt_bud = self.amt_bud

        count_bud = self.count_bud

        count_db = self.count_db

        count_cr = self.count_cr

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if amt_db is not UNSET:
            field_dict["AmtDb"] = amt_db
        if amt_cr is not UNSET:
            field_dict["AmtCr"] = amt_cr
        if amt_db_closed is not UNSET:
            field_dict["AmtDb_Closed"] = amt_db_closed
        if amt_cr_closed is not UNSET:
            field_dict["AmtCr_Closed"] = amt_cr_closed
        if amt_db_memo_posted is not UNSET:
            field_dict["AmtDb_MemoPosted"] = amt_db_memo_posted
        if amt_cr_memo_posted is not UNSET:
            field_dict["AmtCr_MemoPosted"] = amt_cr_memo_posted
        if amt_bud is not UNSET:
            field_dict["AmtBud"] = amt_bud
        if count_bud is not UNSET:
            field_dict["CountBud"] = count_bud
        if count_db is not UNSET:
            field_dict["CountDb"] = count_db
        if count_cr is not UNSET:
            field_dict["CountCr"] = count_cr
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        _date_end = d.pop("DateEnd", UNSET)
        date_end: datetime.datetime | Unset
        if isinstance(_date_end, Unset):
            date_end = UNSET
        else:
            date_end = isoparse(_date_end)

        amt_db = d.pop("AmtDb", UNSET)

        amt_cr = d.pop("AmtCr", UNSET)

        amt_db_closed = d.pop("AmtDb_Closed", UNSET)

        amt_cr_closed = d.pop("AmtCr_Closed", UNSET)

        amt_db_memo_posted = d.pop("AmtDb_MemoPosted", UNSET)

        amt_cr_memo_posted = d.pop("AmtCr_MemoPosted", UNSET)

        amt_bud = d.pop("AmtBud", UNSET)

        count_bud = d.pop("CountBud", UNSET)

        count_db = d.pop("CountDb", UNSET)

        count_cr = d.pop("CountCr", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acmcaprd = cls(
            mca_id=mca_id,
            date_end=date_end,
            amt_db=amt_db,
            amt_cr=amt_cr,
            amt_db_closed=amt_db_closed,
            amt_cr_closed=amt_cr_closed,
            amt_db_memo_posted=amt_db_memo_posted,
            amt_cr_memo_posted=amt_cr_memo_posted,
            amt_bud=amt_bud,
            count_bud=count_bud,
            count_db=count_db,
            count_cr=count_cr,
            ts=ts,
        )

        return acmcaprd

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHAM")


@_attrs_define
class VHAM:
    id: int | Unset = UNSET
    am_typ: int | Unset = UNSET
    des: None | str | Unset = UNSET
    inactive: int | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    amt_note: float | Unset = UNSET
    amt_pmt_ppl: float | Unset = UNSET
    amt_pmt: float | Unset = UNSET
    amt_balloon: float | Unset = UNSET
    amt_salvage: float | Unset = UNSET
    amt_int_fst: float | Unset = UNSET
    date_pmt_fst: datetime.datetime | Unset = UNSET
    date_start: datetime.datetime | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    date_due_balloon: datetime.datetime | Unset = UNSET
    pct_int: float | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    mca_id_cr: None | str | Unset = UNSET
    date_payoff: datetime.datetime | None | Unset = UNSET
    mca_id_db: None | str | Unset = UNSET
    asset_typ: int | None | Unset = UNSET
    amt_mo_depr: float | None | Unset = UNSET
    gl_parent_am_id: int | None | Unset = UNSET
    decline_percent: int | None | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        am_typ = self.am_typ

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        inactive = self.inactive

        ctrl: None | str | Unset
        if isinstance(self.ctrl, Unset):
            ctrl = UNSET
        else:
            ctrl = self.ctrl

        amt_note = self.amt_note

        amt_pmt_ppl = self.amt_pmt_ppl

        amt_pmt = self.amt_pmt

        amt_balloon = self.amt_balloon

        amt_salvage = self.amt_salvage

        amt_int_fst = self.amt_int_fst

        date_pmt_fst: str | Unset = UNSET
        if not isinstance(self.date_pmt_fst, Unset):
            date_pmt_fst = self.date_pmt_fst.isoformat()

        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        date_due_balloon: str | Unset = UNSET
        if not isinstance(self.date_due_balloon, Unset):
            date_due_balloon = self.date_due_balloon.isoformat()

        pct_int = self.pct_int

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        mca_id_cr: None | str | Unset
        if isinstance(self.mca_id_cr, Unset):
            mca_id_cr = UNSET
        else:
            mca_id_cr = self.mca_id_cr

        date_payoff: None | str | Unset
        if isinstance(self.date_payoff, Unset):
            date_payoff = UNSET
        elif isinstance(self.date_payoff, datetime.datetime):
            date_payoff = self.date_payoff.isoformat()
        else:
            date_payoff = self.date_payoff

        mca_id_db: None | str | Unset
        if isinstance(self.mca_id_db, Unset):
            mca_id_db = UNSET
        else:
            mca_id_db = self.mca_id_db

        asset_typ: int | None | Unset
        if isinstance(self.asset_typ, Unset):
            asset_typ = UNSET
        else:
            asset_typ = self.asset_typ

        amt_mo_depr: float | None | Unset
        if isinstance(self.amt_mo_depr, Unset):
            amt_mo_depr = UNSET
        else:
            amt_mo_depr = self.amt_mo_depr

        gl_parent_am_id: int | None | Unset
        if isinstance(self.gl_parent_am_id, Unset):
            gl_parent_am_id = UNSET
        else:
            gl_parent_am_id = self.gl_parent_am_id

        decline_percent: int | None | Unset
        if isinstance(self.decline_percent, Unset):
            decline_percent = UNSET
        else:
            decline_percent = self.decline_percent

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if am_typ is not UNSET:
            field_dict["AmTyp"] = am_typ
        if des is not UNSET:
            field_dict["Des"] = des
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if amt_note is not UNSET:
            field_dict["AmtNote"] = amt_note
        if amt_pmt_ppl is not UNSET:
            field_dict["AmtPmtPpl"] = amt_pmt_ppl
        if amt_pmt is not UNSET:
            field_dict["AmtPmt"] = amt_pmt
        if amt_balloon is not UNSET:
            field_dict["AmtBalloon"] = amt_balloon
        if amt_salvage is not UNSET:
            field_dict["AmtSalvage"] = amt_salvage
        if amt_int_fst is not UNSET:
            field_dict["AmtIntFst"] = amt_int_fst
        if date_pmt_fst is not UNSET:
            field_dict["DatePmtFst"] = date_pmt_fst
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if date_due_balloon is not UNSET:
            field_dict["DateDueBalloon"] = date_due_balloon
        if pct_int is not UNSET:
            field_dict["PctInt"] = pct_int
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if mca_id_cr is not UNSET:
            field_dict["McaIdCr"] = mca_id_cr
        if date_payoff is not UNSET:
            field_dict["DatePayoff"] = date_payoff
        if mca_id_db is not UNSET:
            field_dict["McaIdDb"] = mca_id_db
        if asset_typ is not UNSET:
            field_dict["AssetTyp"] = asset_typ
        if amt_mo_depr is not UNSET:
            field_dict["AmtMoDepr"] = amt_mo_depr
        if gl_parent_am_id is not UNSET:
            field_dict["GlParentAmId"] = gl_parent_am_id
        if decline_percent is not UNSET:
            field_dict["DeclinePercent"] = decline_percent
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        am_typ = d.pop("AmTyp", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        inactive = d.pop("Inactive", UNSET)

        def _parse_ctrl(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl = _parse_ctrl(d.pop("Ctrl", UNSET))

        amt_note = d.pop("AmtNote", UNSET)

        amt_pmt_ppl = d.pop("AmtPmtPpl", UNSET)

        amt_pmt = d.pop("AmtPmt", UNSET)

        amt_balloon = d.pop("AmtBalloon", UNSET)

        amt_salvage = d.pop("AmtSalvage", UNSET)

        amt_int_fst = d.pop("AmtIntFst", UNSET)

        _date_pmt_fst = d.pop("DatePmtFst", UNSET)
        date_pmt_fst: datetime.datetime | Unset
        if isinstance(_date_pmt_fst, Unset):
            date_pmt_fst = UNSET
        else:
            date_pmt_fst = isoparse(_date_pmt_fst)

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

        _date_due_balloon = d.pop("DateDueBalloon", UNSET)
        date_due_balloon: datetime.datetime | Unset
        if isinstance(_date_due_balloon, Unset):
            date_due_balloon = UNSET
        else:
            date_due_balloon = isoparse(_date_due_balloon)

        pct_int = d.pop("PctInt", UNSET)

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_mca_id_cr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_cr = _parse_mca_id_cr(d.pop("McaIdCr", UNSET))

        def _parse_date_payoff(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_payoff_type_0 = isoparse(data)

                return date_payoff_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_payoff = _parse_date_payoff(d.pop("DatePayoff", UNSET))

        def _parse_mca_id_db(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_db = _parse_mca_id_db(d.pop("McaIdDb", UNSET))

        def _parse_asset_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        asset_typ = _parse_asset_typ(d.pop("AssetTyp", UNSET))

        def _parse_amt_mo_depr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_mo_depr = _parse_amt_mo_depr(d.pop("AmtMoDepr", UNSET))

        def _parse_gl_parent_am_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gl_parent_am_id = _parse_gl_parent_am_id(d.pop("GlParentAmId", UNSET))

        def _parse_decline_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decline_percent = _parse_decline_percent(d.pop("DeclinePercent", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vham = cls(
            id=id,
            am_typ=am_typ,
            des=des,
            inactive=inactive,
            ctrl=ctrl,
            amt_note=amt_note,
            amt_pmt_ppl=amt_pmt_ppl,
            amt_pmt=amt_pmt,
            amt_balloon=amt_balloon,
            amt_salvage=amt_salvage,
            amt_int_fst=amt_int_fst,
            date_pmt_fst=date_pmt_fst,
            date_start=date_start,
            date_end=date_end,
            date_due_balloon=date_due_balloon,
            pct_int=pct_int,
            mca_id=mca_id,
            mca_id_cr=mca_id_cr,
            date_payoff=date_payoff,
            mca_id_db=mca_id_db,
            asset_typ=asset_typ,
            amt_mo_depr=amt_mo_depr,
            gl_parent_am_id=gl_parent_am_id,
            decline_percent=decline_percent,
            ts=ts,
        )

        return vham

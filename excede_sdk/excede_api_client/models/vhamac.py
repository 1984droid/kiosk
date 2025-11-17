from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHAMAC")


@_attrs_define
class VHAMAC:
    am_id: int | Unset = UNSET
    am_typ: int | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    amt_note: float | Unset = UNSET
    amt_salvage: float | Unset = UNSET
    des: None | str | Unset = UNSET
    date_pmt: datetime.datetime | None | Unset = UNSET
    date_start: datetime.datetime | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET
    ctrl_cr: None | str | Unset = UNSET
    amt_pmt: float | None | Unset = UNSET
    amt_int: float | None | Unset = UNSET
    amt_ppl: float | None | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    mca_id_db: None | str | Unset = UNSET
    mca_id_cr: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        am_id = self.am_id

        am_typ = self.am_typ

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        amt_note = self.amt_note

        amt_salvage = self.amt_salvage

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        date_pmt: None | str | Unset
        if isinstance(self.date_pmt, Unset):
            date_pmt = UNSET
        elif isinstance(self.date_pmt, datetime.datetime):
            date_pmt = self.date_pmt.isoformat()
        else:
            date_pmt = self.date_pmt

        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        ctrl_cr: None | str | Unset
        if isinstance(self.ctrl_cr, Unset):
            ctrl_cr = UNSET
        else:
            ctrl_cr = self.ctrl_cr

        amt_pmt: float | None | Unset
        if isinstance(self.amt_pmt, Unset):
            amt_pmt = UNSET
        else:
            amt_pmt = self.amt_pmt

        amt_int: float | None | Unset
        if isinstance(self.amt_int, Unset):
            amt_int = UNSET
        else:
            amt_int = self.amt_int

        amt_ppl: float | None | Unset
        if isinstance(self.amt_ppl, Unset):
            amt_ppl = UNSET
        else:
            amt_ppl = self.amt_ppl

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        mca_id_db: None | str | Unset
        if isinstance(self.mca_id_db, Unset):
            mca_id_db = UNSET
        else:
            mca_id_db = self.mca_id_db

        mca_id_cr: None | str | Unset
        if isinstance(self.mca_id_cr, Unset):
            mca_id_cr = UNSET
        else:
            mca_id_cr = self.mca_id_cr

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if am_id is not UNSET:
            field_dict["AmId"] = am_id
        if am_typ is not UNSET:
            field_dict["AmTyp"] = am_typ
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if amt_note is not UNSET:
            field_dict["AmtNote"] = amt_note
        if amt_salvage is not UNSET:
            field_dict["AmtSalvage"] = amt_salvage
        if des is not UNSET:
            field_dict["Des"] = des
        if date_pmt is not UNSET:
            field_dict["DatePmt"] = date_pmt
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if ctrl_cr is not UNSET:
            field_dict["Ctrl_Cr"] = ctrl_cr
        if amt_pmt is not UNSET:
            field_dict["AmtPmt"] = amt_pmt
        if amt_int is not UNSET:
            field_dict["AmtInt"] = amt_int
        if amt_ppl is not UNSET:
            field_dict["AmtPpl"] = amt_ppl
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if mca_id_db is not UNSET:
            field_dict["McaIdDb"] = mca_id_db
        if mca_id_cr is not UNSET:
            field_dict["McaIdCr"] = mca_id_cr

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        am_id = d.pop("AmId", UNSET)

        am_typ = d.pop("AmTyp", UNSET)

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        amt_note = d.pop("AmtNote", UNSET)

        amt_salvage = d.pop("AmtSalvage", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_date_pmt(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_pmt_type_0 = isoparse(data)

                return date_pmt_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_pmt = _parse_date_pmt(d.pop("DatePmt", UNSET))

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

        def _parse_ctrl_cr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl_cr = _parse_ctrl_cr(d.pop("Ctrl_Cr", UNSET))

        def _parse_amt_pmt(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_pmt = _parse_amt_pmt(d.pop("AmtPmt", UNSET))

        def _parse_amt_int(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_int = _parse_amt_int(d.pop("AmtInt", UNSET))

        def _parse_amt_ppl(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_ppl = _parse_amt_ppl(d.pop("AmtPpl", UNSET))

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_mca_id_db(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_db = _parse_mca_id_db(d.pop("McaIdDb", UNSET))

        def _parse_mca_id_cr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_cr = _parse_mca_id_cr(d.pop("McaIdCr", UNSET))

        vhamac = cls(
            am_id=am_id,
            am_typ=am_typ,
            unt_id=unt_id,
            amt_note=amt_note,
            amt_salvage=amt_salvage,
            des=des,
            date_pmt=date_pmt,
            date_start=date_start,
            date_end=date_end,
            ctrl_cr=ctrl_cr,
            amt_pmt=amt_pmt,
            amt_int=amt_int,
            amt_ppl=amt_ppl,
            mca_id=mca_id,
            mca_id_db=mca_id_db,
            mca_id_cr=mca_id_cr,
        )

        return vhamac

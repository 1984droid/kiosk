from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPILRVHDEP")


@_attrs_define
class PSAPILRVHDEP:
    id: int | None | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    date_start: datetime.datetime | None | Unset = UNSET
    date_end: datetime.datetime | None | Unset = UNSET
    months: int | None | Unset = UNSET
    amt_note: float | None | Unset = UNSET
    amt_salvage: float | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    mca_id_cr: None | str | Unset = UNSET
    mca_id_db: None | str | Unset = UNSET
    mo_depr: float | None | Unset = UNSET
    am_typ: int | None | Unset = UNSET
    inactive: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        date_start: None | str | Unset
        if isinstance(self.date_start, Unset):
            date_start = UNSET
        elif isinstance(self.date_start, datetime.datetime):
            date_start = self.date_start.isoformat()
        else:
            date_start = self.date_start

        date_end: None | str | Unset
        if isinstance(self.date_end, Unset):
            date_end = UNSET
        elif isinstance(self.date_end, datetime.datetime):
            date_end = self.date_end.isoformat()
        else:
            date_end = self.date_end

        months: int | None | Unset
        if isinstance(self.months, Unset):
            months = UNSET
        else:
            months = self.months

        amt_note: float | None | Unset
        if isinstance(self.amt_note, Unset):
            amt_note = UNSET
        else:
            amt_note = self.amt_note

        amt_salvage = self.amt_salvage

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

        mca_id_db: None | str | Unset
        if isinstance(self.mca_id_db, Unset):
            mca_id_db = UNSET
        else:
            mca_id_db = self.mca_id_db

        mo_depr: float | None | Unset
        if isinstance(self.mo_depr, Unset):
            mo_depr = UNSET
        else:
            mo_depr = self.mo_depr

        am_typ: int | None | Unset
        if isinstance(self.am_typ, Unset):
            am_typ = UNSET
        else:
            am_typ = self.am_typ

        inactive = self.inactive

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if des is not UNSET:
            field_dict["Des"] = des
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if months is not UNSET:
            field_dict["Months"] = months
        if amt_note is not UNSET:
            field_dict["AmtNote"] = amt_note
        if amt_salvage is not UNSET:
            field_dict["AmtSalvage"] = amt_salvage
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if mca_id_cr is not UNSET:
            field_dict["McaIdCr"] = mca_id_cr
        if mca_id_db is not UNSET:
            field_dict["McaIdDb"] = mca_id_db
        if mo_depr is not UNSET:
            field_dict["MoDepr"] = mo_depr
        if am_typ is not UNSET:
            field_dict["AmTyp"] = am_typ
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_date_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_start_type_0 = isoparse(data)

                return date_start_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_start = _parse_date_start(d.pop("DateStart", UNSET))

        def _parse_date_end(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_end_type_0 = isoparse(data)

                return date_end_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_end = _parse_date_end(d.pop("DateEnd", UNSET))

        def _parse_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        months = _parse_months(d.pop("Months", UNSET))

        def _parse_amt_note(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_note = _parse_amt_note(d.pop("AmtNote", UNSET))

        amt_salvage = d.pop("AmtSalvage", UNSET)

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

        def _parse_mca_id_db(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_db = _parse_mca_id_db(d.pop("McaIdDb", UNSET))

        def _parse_mo_depr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mo_depr = _parse_mo_depr(d.pop("MoDepr", UNSET))

        def _parse_am_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        am_typ = _parse_am_typ(d.pop("AmTyp", UNSET))

        inactive = d.pop("Inactive", UNSET)

        psapilrvhdep = cls(
            id=id,
            unt_id=unt_id,
            des=des,
            date_start=date_start,
            date_end=date_end,
            months=months,
            amt_note=amt_note,
            amt_salvage=amt_salvage,
            mca_id=mca_id,
            mca_id_cr=mca_id_cr,
            mca_id_db=mca_id_db,
            mo_depr=mo_depr,
            am_typ=am_typ,
            inactive=inactive,
        )

        return psapilrvhdep

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="RPTACTRI")


@_attrs_define
class RPTACTRI:
    mca_id: None | str | Unset = UNSET
    class_: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    amt_beg: float | None | Unset = UNSET
    amt_db: float | None | Unset = UNSET
    amt_cr: float | None | Unset = UNSET
    amt_end: float | None | Unset = UNSET
    amt_chg: float | None | Unset = UNSET
    date_end: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        class_: None | str | Unset
        if isinstance(self.class_, Unset):
            class_ = UNSET
        else:
            class_ = self.class_

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        amt_beg: float | None | Unset
        if isinstance(self.amt_beg, Unset):
            amt_beg = UNSET
        else:
            amt_beg = self.amt_beg

        amt_db: float | None | Unset
        if isinstance(self.amt_db, Unset):
            amt_db = UNSET
        else:
            amt_db = self.amt_db

        amt_cr: float | None | Unset
        if isinstance(self.amt_cr, Unset):
            amt_cr = UNSET
        else:
            amt_cr = self.amt_cr

        amt_end: float | None | Unset
        if isinstance(self.amt_end, Unset):
            amt_end = UNSET
        else:
            amt_end = self.amt_end

        amt_chg: float | None | Unset
        if isinstance(self.amt_chg, Unset):
            amt_chg = UNSET
        else:
            amt_chg = self.amt_chg

        date_end: str | Unset = UNSET
        if not isinstance(self.date_end, Unset):
            date_end = self.date_end.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if class_ is not UNSET:
            field_dict["Class"] = class_
        if des is not UNSET:
            field_dict["Des"] = des
        if amt_beg is not UNSET:
            field_dict["AmtBeg"] = amt_beg
        if amt_db is not UNSET:
            field_dict["AmtDb"] = amt_db
        if amt_cr is not UNSET:
            field_dict["AmtCr"] = amt_cr
        if amt_end is not UNSET:
            field_dict["AmtEnd"] = amt_end
        if amt_chg is not UNSET:
            field_dict["AmtChg"] = amt_chg
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end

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

        def _parse_class_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        class_ = _parse_class_(d.pop("Class", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_amt_beg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_beg = _parse_amt_beg(d.pop("AmtBeg", UNSET))

        def _parse_amt_db(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_db = _parse_amt_db(d.pop("AmtDb", UNSET))

        def _parse_amt_cr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_cr = _parse_amt_cr(d.pop("AmtCr", UNSET))

        def _parse_amt_end(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_end = _parse_amt_end(d.pop("AmtEnd", UNSET))

        def _parse_amt_chg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_chg = _parse_amt_chg(d.pop("AmtChg", UNSET))

        _date_end = d.pop("DateEnd", UNSET)
        date_end: datetime.datetime | Unset
        if isinstance(_date_end, Unset):
            date_end = UNSET
        else:
            date_end = isoparse(_date_end)

        rptactri = cls(
            mca_id=mca_id,
            class_=class_,
            des=des,
            amt_beg=amt_beg,
            amt_db=amt_db,
            amt_cr=amt_cr,
            amt_end=amt_end,
            amt_chg=amt_chg,
            date_end=date_end,
        )

        return rptactri

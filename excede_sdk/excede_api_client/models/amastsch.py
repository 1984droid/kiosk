from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AMASTSCH")


@_attrs_define
class AMASTSCH:
    id: int | Unset = UNSET
    parent_itm_id: int | Unset = UNSET
    amt_pmt: float | Unset = UNSET
    amt_int: float | Unset = UNSET
    amt_ppl: float | Unset = UNSET
    amt_bal: float | Unset = UNSET
    date_pmt: datetime.datetime | Unset = UNSET
    je_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        parent_itm_id = self.parent_itm_id

        amt_pmt = self.amt_pmt

        amt_int = self.amt_int

        amt_ppl = self.amt_ppl

        amt_bal = self.amt_bal

        date_pmt: str | Unset = UNSET
        if not isinstance(self.date_pmt, Unset):
            date_pmt = self.date_pmt.isoformat()

        je_id: int | None | Unset
        if isinstance(self.je_id, Unset):
            je_id = UNSET
        else:
            je_id = self.je_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if parent_itm_id is not UNSET:
            field_dict["ParentItmId"] = parent_itm_id
        if amt_pmt is not UNSET:
            field_dict["AmtPmt"] = amt_pmt
        if amt_int is not UNSET:
            field_dict["AmtInt"] = amt_int
        if amt_ppl is not UNSET:
            field_dict["AmtPpl"] = amt_ppl
        if amt_bal is not UNSET:
            field_dict["AmtBal"] = amt_bal
        if date_pmt is not UNSET:
            field_dict["DatePmt"] = date_pmt
        if je_id is not UNSET:
            field_dict["JeId"] = je_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        parent_itm_id = d.pop("ParentItmId", UNSET)

        amt_pmt = d.pop("AmtPmt", UNSET)

        amt_int = d.pop("AmtInt", UNSET)

        amt_ppl = d.pop("AmtPpl", UNSET)

        amt_bal = d.pop("AmtBal", UNSET)

        _date_pmt = d.pop("DatePmt", UNSET)
        date_pmt: datetime.datetime | Unset
        if isinstance(_date_pmt, Unset):
            date_pmt = UNSET
        else:
            date_pmt = isoparse(_date_pmt)

        def _parse_je_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        je_id = _parse_je_id(d.pop("JeId", UNSET))

        amastsch = cls(
            id=id,
            parent_itm_id=parent_itm_id,
            amt_pmt=amt_pmt,
            amt_int=amt_int,
            amt_ppl=amt_ppl,
            amt_bal=amt_bal,
            date_pmt=date_pmt,
            je_id=je_id,
        )

        return amastsch

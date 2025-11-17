from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACMEM")


@_attrs_define
class ACMEM:
    id: None | str | Unset = UNSET
    mem_typ_id: None | str | Unset = UNSET
    ac_typ: int | Unset = UNSET
    ac_id: None | str | Unset = UNSET
    ac_name: None | str | Unset = UNSET
    ac_addr_1: None | str | Unset = UNSET
    ac_addr_2: None | str | Unset = UNSET
    ac_city: None | str | Unset = UNSET
    ac_county: None | str | Unset = UNSET
    ac_state: None | str | Unset = UNSET
    ac_post: None | str | Unset = UNSET
    ac_country: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    amt: float | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_invoice: datetime.datetime | Unset = UNSET
    date_due: datetime.datetime | Unset = UNSET
    date_disc: datetime.datetime | Unset = UNSET
    amt_disc: float | Unset = UNSET
    je_id: int | Unset = UNSET
    posted: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        mem_typ_id: None | str | Unset
        if isinstance(self.mem_typ_id, Unset):
            mem_typ_id = UNSET
        else:
            mem_typ_id = self.mem_typ_id

        ac_typ = self.ac_typ

        ac_id: None | str | Unset
        if isinstance(self.ac_id, Unset):
            ac_id = UNSET
        else:
            ac_id = self.ac_id

        ac_name: None | str | Unset
        if isinstance(self.ac_name, Unset):
            ac_name = UNSET
        else:
            ac_name = self.ac_name

        ac_addr_1: None | str | Unset
        if isinstance(self.ac_addr_1, Unset):
            ac_addr_1 = UNSET
        else:
            ac_addr_1 = self.ac_addr_1

        ac_addr_2: None | str | Unset
        if isinstance(self.ac_addr_2, Unset):
            ac_addr_2 = UNSET
        else:
            ac_addr_2 = self.ac_addr_2

        ac_city: None | str | Unset
        if isinstance(self.ac_city, Unset):
            ac_city = UNSET
        else:
            ac_city = self.ac_city

        ac_county: None | str | Unset
        if isinstance(self.ac_county, Unset):
            ac_county = UNSET
        else:
            ac_county = self.ac_county

        ac_state: None | str | Unset
        if isinstance(self.ac_state, Unset):
            ac_state = UNSET
        else:
            ac_state = self.ac_state

        ac_post: None | str | Unset
        if isinstance(self.ac_post, Unset):
            ac_post = UNSET
        else:
            ac_post = self.ac_post

        ac_country: None | str | Unset
        if isinstance(self.ac_country, Unset):
            ac_country = UNSET
        else:
            ac_country = self.ac_country

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        amt = self.amt

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_invoice: str | Unset = UNSET
        if not isinstance(self.date_invoice, Unset):
            date_invoice = self.date_invoice.isoformat()

        date_due: str | Unset = UNSET
        if not isinstance(self.date_due, Unset):
            date_due = self.date_due.isoformat()

        date_disc: str | Unset = UNSET
        if not isinstance(self.date_disc, Unset):
            date_disc = self.date_disc.isoformat()

        amt_disc = self.amt_disc

        je_id = self.je_id

        posted = self.posted

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if mem_typ_id is not UNSET:
            field_dict["MemTypId"] = mem_typ_id
        if ac_typ is not UNSET:
            field_dict["AcTyp"] = ac_typ
        if ac_id is not UNSET:
            field_dict["AcId"] = ac_id
        if ac_name is not UNSET:
            field_dict["AcName"] = ac_name
        if ac_addr_1 is not UNSET:
            field_dict["AcAddr1"] = ac_addr_1
        if ac_addr_2 is not UNSET:
            field_dict["AcAddr2"] = ac_addr_2
        if ac_city is not UNSET:
            field_dict["AcCity"] = ac_city
        if ac_county is not UNSET:
            field_dict["AcCounty"] = ac_county
        if ac_state is not UNSET:
            field_dict["AcState"] = ac_state
        if ac_post is not UNSET:
            field_dict["AcPost"] = ac_post
        if ac_country is not UNSET:
            field_dict["AcCountry"] = ac_country
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if des is not UNSET:
            field_dict["Des"] = des
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if amt is not UNSET:
            field_dict["Amt"] = amt
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_invoice is not UNSET:
            field_dict["DateInvoice"] = date_invoice
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if date_disc is not UNSET:
            field_dict["DateDisc"] = date_disc
        if amt_disc is not UNSET:
            field_dict["AmtDisc"] = amt_disc
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

        def _parse_mem_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mem_typ_id = _parse_mem_typ_id(d.pop("MemTypId", UNSET))

        ac_typ = d.pop("AcTyp", UNSET)

        def _parse_ac_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_id = _parse_ac_id(d.pop("AcId", UNSET))

        def _parse_ac_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_name = _parse_ac_name(d.pop("AcName", UNSET))

        def _parse_ac_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_addr_1 = _parse_ac_addr_1(d.pop("AcAddr1", UNSET))

        def _parse_ac_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_addr_2 = _parse_ac_addr_2(d.pop("AcAddr2", UNSET))

        def _parse_ac_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_city = _parse_ac_city(d.pop("AcCity", UNSET))

        def _parse_ac_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_county = _parse_ac_county(d.pop("AcCounty", UNSET))

        def _parse_ac_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_state = _parse_ac_state(d.pop("AcState", UNSET))

        def _parse_ac_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_post = _parse_ac_post(d.pop("AcPost", UNSET))

        def _parse_ac_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_country = _parse_ac_country(d.pop("AcCountry", UNSET))

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        amt = d.pop("Amt", UNSET)

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        _date_invoice = d.pop("DateInvoice", UNSET)
        date_invoice: datetime.datetime | Unset
        if isinstance(_date_invoice, Unset):
            date_invoice = UNSET
        else:
            date_invoice = isoparse(_date_invoice)

        _date_due = d.pop("DateDue", UNSET)
        date_due: datetime.datetime | Unset
        if isinstance(_date_due, Unset):
            date_due = UNSET
        else:
            date_due = isoparse(_date_due)

        _date_disc = d.pop("DateDisc", UNSET)
        date_disc: datetime.datetime | Unset
        if isinstance(_date_disc, Unset):
            date_disc = UNSET
        else:
            date_disc = isoparse(_date_disc)

        amt_disc = d.pop("AmtDisc", UNSET)

        je_id = d.pop("JeId", UNSET)

        posted = d.pop("Posted", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acmem = cls(
            id=id,
            mem_typ_id=mem_typ_id,
            ac_typ=ac_typ,
            ac_id=ac_id,
            ac_name=ac_name,
            ac_addr_1=ac_addr_1,
            ac_addr_2=ac_addr_2,
            ac_city=ac_city,
            ac_county=ac_county,
            ac_state=ac_state,
            ac_post=ac_post,
            ac_country=ac_country,
            ref=ref,
            des=des,
            emp_id=emp_id,
            amt=amt,
            trm_id=trm_id,
            date_create=date_create,
            date_invoice=date_invoice,
            date_due=date_due,
            date_disc=date_disc,
            amt_disc=amt_disc,
            je_id=je_id,
            posted=posted,
            brn_id=brn_id,
            ts=ts,
        )

        return acmem

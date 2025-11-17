from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACDEP")


@_attrs_define
class ACDEP:
    id: None | str | Unset = UNSET
    dep_typ_id: None | str | Unset = UNSET
    bnk_id: None | str | Unset = UNSET
    bnk_name: None | str | Unset = UNSET
    bnk_addr_1: None | str | Unset = UNSET
    bnk_addr_2: None | str | Unset = UNSET
    bnk_city: None | str | Unset = UNSET
    bnk_state: None | str | Unset = UNSET
    bnk_post: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    amt: float | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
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

        dep_typ_id: None | str | Unset
        if isinstance(self.dep_typ_id, Unset):
            dep_typ_id = UNSET
        else:
            dep_typ_id = self.dep_typ_id

        bnk_id: None | str | Unset
        if isinstance(self.bnk_id, Unset):
            bnk_id = UNSET
        else:
            bnk_id = self.bnk_id

        bnk_name: None | str | Unset
        if isinstance(self.bnk_name, Unset):
            bnk_name = UNSET
        else:
            bnk_name = self.bnk_name

        bnk_addr_1: None | str | Unset
        if isinstance(self.bnk_addr_1, Unset):
            bnk_addr_1 = UNSET
        else:
            bnk_addr_1 = self.bnk_addr_1

        bnk_addr_2: None | str | Unset
        if isinstance(self.bnk_addr_2, Unset):
            bnk_addr_2 = UNSET
        else:
            bnk_addr_2 = self.bnk_addr_2

        bnk_city: None | str | Unset
        if isinstance(self.bnk_city, Unset):
            bnk_city = UNSET
        else:
            bnk_city = self.bnk_city

        bnk_state: None | str | Unset
        if isinstance(self.bnk_state, Unset):
            bnk_state = UNSET
        else:
            bnk_state = self.bnk_state

        bnk_post: None | str | Unset
        if isinstance(self.bnk_post, Unset):
            bnk_post = UNSET
        else:
            bnk_post = self.bnk_post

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

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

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
        if dep_typ_id is not UNSET:
            field_dict["DepTypId"] = dep_typ_id
        if bnk_id is not UNSET:
            field_dict["BnkId"] = bnk_id
        if bnk_name is not UNSET:
            field_dict["BnkName"] = bnk_name
        if bnk_addr_1 is not UNSET:
            field_dict["BnkAddr1"] = bnk_addr_1
        if bnk_addr_2 is not UNSET:
            field_dict["BnkAddr2"] = bnk_addr_2
        if bnk_city is not UNSET:
            field_dict["BnkCity"] = bnk_city
        if bnk_state is not UNSET:
            field_dict["BnkState"] = bnk_state
        if bnk_post is not UNSET:
            field_dict["BnkPost"] = bnk_post
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if des is not UNSET:
            field_dict["Des"] = des
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if amt is not UNSET:
            field_dict["Amt"] = amt
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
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

        def _parse_dep_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dep_typ_id = _parse_dep_typ_id(d.pop("DepTypId", UNSET))

        def _parse_bnk_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bnk_id = _parse_bnk_id(d.pop("BnkId", UNSET))

        def _parse_bnk_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bnk_name = _parse_bnk_name(d.pop("BnkName", UNSET))

        def _parse_bnk_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bnk_addr_1 = _parse_bnk_addr_1(d.pop("BnkAddr1", UNSET))

        def _parse_bnk_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bnk_addr_2 = _parse_bnk_addr_2(d.pop("BnkAddr2", UNSET))

        def _parse_bnk_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bnk_city = _parse_bnk_city(d.pop("BnkCity", UNSET))

        def _parse_bnk_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bnk_state = _parse_bnk_state(d.pop("BnkState", UNSET))

        def _parse_bnk_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bnk_post = _parse_bnk_post(d.pop("BnkPost", UNSET))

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

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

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

        acdep = cls(
            id=id,
            dep_typ_id=dep_typ_id,
            bnk_id=bnk_id,
            bnk_name=bnk_name,
            bnk_addr_1=bnk_addr_1,
            bnk_addr_2=bnk_addr_2,
            bnk_city=bnk_city,
            bnk_state=bnk_state,
            bnk_post=bnk_post,
            ref=ref,
            des=des,
            emp_id=emp_id,
            amt=amt,
            date_create=date_create,
            je_id=je_id,
            posted=posted,
            brn_id=brn_id,
            ts=ts,
        )

        return acdep

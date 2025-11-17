from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCUSCON")


@_attrs_define
class COCUSCON:
    id: int | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    addr_1: None | str | Unset = UNSET
    addr_2: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    county: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    post: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    phone_home: None | str | Unset = UNSET
    phone_home_ext: None | str | Unset = UNSET
    phone_work: None | str | Unset = UNSET
    phone_work_ext: None | str | Unset = UNSET
    phone_other: None | str | Unset = UNSET
    phone_other_ext: None | str | Unset = UNSET
    phone_fax: None | str | Unset = UNSET
    email_home: None | str | Unset = UNSET
    email_work: None | str | Unset = UNSET
    email_other: None | str | Unset = UNSET
    typ: None | str | Unset = UNSET
    department: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        addr_1: None | str | Unset
        if isinstance(self.addr_1, Unset):
            addr_1 = UNSET
        else:
            addr_1 = self.addr_1

        addr_2: None | str | Unset
        if isinstance(self.addr_2, Unset):
            addr_2 = UNSET
        else:
            addr_2 = self.addr_2

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        county: None | str | Unset
        if isinstance(self.county, Unset):
            county = UNSET
        else:
            county = self.county

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        post: None | str | Unset
        if isinstance(self.post, Unset):
            post = UNSET
        else:
            post = self.post

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        phone_home: None | str | Unset
        if isinstance(self.phone_home, Unset):
            phone_home = UNSET
        else:
            phone_home = self.phone_home

        phone_home_ext: None | str | Unset
        if isinstance(self.phone_home_ext, Unset):
            phone_home_ext = UNSET
        else:
            phone_home_ext = self.phone_home_ext

        phone_work: None | str | Unset
        if isinstance(self.phone_work, Unset):
            phone_work = UNSET
        else:
            phone_work = self.phone_work

        phone_work_ext: None | str | Unset
        if isinstance(self.phone_work_ext, Unset):
            phone_work_ext = UNSET
        else:
            phone_work_ext = self.phone_work_ext

        phone_other: None | str | Unset
        if isinstance(self.phone_other, Unset):
            phone_other = UNSET
        else:
            phone_other = self.phone_other

        phone_other_ext: None | str | Unset
        if isinstance(self.phone_other_ext, Unset):
            phone_other_ext = UNSET
        else:
            phone_other_ext = self.phone_other_ext

        phone_fax: None | str | Unset
        if isinstance(self.phone_fax, Unset):
            phone_fax = UNSET
        else:
            phone_fax = self.phone_fax

        email_home: None | str | Unset
        if isinstance(self.email_home, Unset):
            email_home = UNSET
        else:
            email_home = self.email_home

        email_work: None | str | Unset
        if isinstance(self.email_work, Unset):
            email_work = UNSET
        else:
            email_work = self.email_work

        email_other: None | str | Unset
        if isinstance(self.email_other, Unset):
            email_other = UNSET
        else:
            email_other = self.email_other

        typ: None | str | Unset
        if isinstance(self.typ, Unset):
            typ = UNSET
        else:
            typ = self.typ

        department: None | str | Unset
        if isinstance(self.department, Unset):
            department = UNSET
        else:
            department = self.department

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if name is not UNSET:
            field_dict["Name"] = name
        if addr_1 is not UNSET:
            field_dict["Addr1"] = addr_1
        if addr_2 is not UNSET:
            field_dict["Addr2"] = addr_2
        if city is not UNSET:
            field_dict["City"] = city
        if county is not UNSET:
            field_dict["County"] = county
        if state is not UNSET:
            field_dict["State"] = state
        if post is not UNSET:
            field_dict["Post"] = post
        if country is not UNSET:
            field_dict["Country"] = country
        if phone_home is not UNSET:
            field_dict["PhoneHome"] = phone_home
        if phone_home_ext is not UNSET:
            field_dict["PhoneHomeExt"] = phone_home_ext
        if phone_work is not UNSET:
            field_dict["PhoneWork"] = phone_work
        if phone_work_ext is not UNSET:
            field_dict["PhoneWorkExt"] = phone_work_ext
        if phone_other is not UNSET:
            field_dict["PhoneOther"] = phone_other
        if phone_other_ext is not UNSET:
            field_dict["PhoneOtherExt"] = phone_other_ext
        if phone_fax is not UNSET:
            field_dict["PhoneFax"] = phone_fax
        if email_home is not UNSET:
            field_dict["EmailHome"] = email_home
        if email_work is not UNSET:
            field_dict["EmailWork"] = email_work
        if email_other is not UNSET:
            field_dict["EmailOther"] = email_other
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if department is not UNSET:
            field_dict["Department"] = department
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        addr_1 = _parse_addr_1(d.pop("Addr1", UNSET))

        def _parse_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        addr_2 = _parse_addr_2(d.pop("Addr2", UNSET))

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("City", UNSET))

        def _parse_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        county = _parse_county(d.pop("County", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("State", UNSET))

        def _parse_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        post = _parse_post(d.pop("Post", UNSET))

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("Country", UNSET))

        def _parse_phone_home(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_home = _parse_phone_home(d.pop("PhoneHome", UNSET))

        def _parse_phone_home_ext(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_home_ext = _parse_phone_home_ext(d.pop("PhoneHomeExt", UNSET))

        def _parse_phone_work(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_work = _parse_phone_work(d.pop("PhoneWork", UNSET))

        def _parse_phone_work_ext(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_work_ext = _parse_phone_work_ext(d.pop("PhoneWorkExt", UNSET))

        def _parse_phone_other(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_other = _parse_phone_other(d.pop("PhoneOther", UNSET))

        def _parse_phone_other_ext(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_other_ext = _parse_phone_other_ext(d.pop("PhoneOtherExt", UNSET))

        def _parse_phone_fax(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_fax = _parse_phone_fax(d.pop("PhoneFax", UNSET))

        def _parse_email_home(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_home = _parse_email_home(d.pop("EmailHome", UNSET))

        def _parse_email_work(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_work = _parse_email_work(d.pop("EmailWork", UNSET))

        def _parse_email_other(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_other = _parse_email_other(d.pop("EmailOther", UNSET))

        def _parse_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ = _parse_typ(d.pop("Typ", UNSET))

        def _parse_department(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        department = _parse_department(d.pop("Department", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cocuscon = cls(
            id=id,
            cus_id=cus_id,
            name=name,
            addr_1=addr_1,
            addr_2=addr_2,
            city=city,
            county=county,
            state=state,
            post=post,
            country=country,
            phone_home=phone_home,
            phone_home_ext=phone_home_ext,
            phone_work=phone_work,
            phone_work_ext=phone_work_ext,
            phone_other=phone_other,
            phone_other_ext=phone_other_ext,
            phone_fax=phone_fax,
            email_home=email_home,
            email_work=email_work,
            email_other=email_other,
            typ=typ,
            department=department,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return cocuscon

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COEMP")


@_attrs_define
class COEMP:
    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    name_first: None | str | Unset = UNSET
    name_middle: None | str | Unset = UNSET
    name_last: None | str | Unset = UNSET
    name_nick: None | str | Unset = UNSET
    addr_1: None | str | Unset = UNSET
    addr_2: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    county: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    post: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    phone_1: None | str | Unset = UNSET
    phone_2: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    ssn: None | str | Unset = UNSET
    typ: None | str | Unset = UNSET
    tel_id: None | str | Unset = UNSET
    hierarchy: None | str | Unset = UNSET
    role: int | Unset = UNSET
    dept: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    password: None | str | Unset = UNSET
    inc_shop_floor: int | Unset = UNSET
    amt_cost_hrs_shop_reg: float | Unset = UNSET
    amt_cost_hrs_shop_ovr: float | Unset = UNSET
    amt_cost_hrs_shop_dbl: float | Unset = UNSET
    amt_cost_hrs_road_reg: float | Unset = UNSET
    amt_cost_hrs_road_ovr: float | Unset = UNSET
    amt_cost_hrs_road_dbl: float | Unset = UNSET
    dsb_typ_id: None | str | Unset = UNSET
    mem_typ_id: None | str | Unset = UNSET
    rec_typ_id: None | str | Unset = UNSET
    date_hire: datetime.datetime | Unset = UNSET
    date_term: datetime.datetime | Unset = UNSET
    inactive: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    emp_misc_1: None | str | Unset = UNSET
    emp_misc_2: None | str | Unset = UNSET
    emp_misc_3: None | str | Unset = UNSET
    emp_misc_4: None | str | Unset = UNSET
    emp_misc_5: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        name_first: None | str | Unset
        if isinstance(self.name_first, Unset):
            name_first = UNSET
        else:
            name_first = self.name_first

        name_middle: None | str | Unset
        if isinstance(self.name_middle, Unset):
            name_middle = UNSET
        else:
            name_middle = self.name_middle

        name_last: None | str | Unset
        if isinstance(self.name_last, Unset):
            name_last = UNSET
        else:
            name_last = self.name_last

        name_nick: None | str | Unset
        if isinstance(self.name_nick, Unset):
            name_nick = UNSET
        else:
            name_nick = self.name_nick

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

        phone_1: None | str | Unset
        if isinstance(self.phone_1, Unset):
            phone_1 = UNSET
        else:
            phone_1 = self.phone_1

        phone_2: None | str | Unset
        if isinstance(self.phone_2, Unset):
            phone_2 = UNSET
        else:
            phone_2 = self.phone_2

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        ssn: None | str | Unset
        if isinstance(self.ssn, Unset):
            ssn = UNSET
        else:
            ssn = self.ssn

        typ: None | str | Unset
        if isinstance(self.typ, Unset):
            typ = UNSET
        else:
            typ = self.typ

        tel_id: None | str | Unset
        if isinstance(self.tel_id, Unset):
            tel_id = UNSET
        else:
            tel_id = self.tel_id

        hierarchy: None | str | Unset
        if isinstance(self.hierarchy, Unset):
            hierarchy = UNSET
        else:
            hierarchy = self.hierarchy

        role = self.role

        dept: None | str | Unset
        if isinstance(self.dept, Unset):
            dept = UNSET
        else:
            dept = self.dept

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        inc_shop_floor = self.inc_shop_floor

        amt_cost_hrs_shop_reg = self.amt_cost_hrs_shop_reg

        amt_cost_hrs_shop_ovr = self.amt_cost_hrs_shop_ovr

        amt_cost_hrs_shop_dbl = self.amt_cost_hrs_shop_dbl

        amt_cost_hrs_road_reg = self.amt_cost_hrs_road_reg

        amt_cost_hrs_road_ovr = self.amt_cost_hrs_road_ovr

        amt_cost_hrs_road_dbl = self.amt_cost_hrs_road_dbl

        dsb_typ_id: None | str | Unset
        if isinstance(self.dsb_typ_id, Unset):
            dsb_typ_id = UNSET
        else:
            dsb_typ_id = self.dsb_typ_id

        mem_typ_id: None | str | Unset
        if isinstance(self.mem_typ_id, Unset):
            mem_typ_id = UNSET
        else:
            mem_typ_id = self.mem_typ_id

        rec_typ_id: None | str | Unset
        if isinstance(self.rec_typ_id, Unset):
            rec_typ_id = UNSET
        else:
            rec_typ_id = self.rec_typ_id

        date_hire: str | Unset = UNSET
        if not isinstance(self.date_hire, Unset):
            date_hire = self.date_hire.isoformat()

        date_term: str | Unset = UNSET
        if not isinstance(self.date_term, Unset):
            date_term = self.date_term.isoformat()

        inactive = self.inactive

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        emp_misc_1: None | str | Unset
        if isinstance(self.emp_misc_1, Unset):
            emp_misc_1 = UNSET
        else:
            emp_misc_1 = self.emp_misc_1

        emp_misc_2: None | str | Unset
        if isinstance(self.emp_misc_2, Unset):
            emp_misc_2 = UNSET
        else:
            emp_misc_2 = self.emp_misc_2

        emp_misc_3: None | str | Unset
        if isinstance(self.emp_misc_3, Unset):
            emp_misc_3 = UNSET
        else:
            emp_misc_3 = self.emp_misc_3

        emp_misc_4: None | str | Unset
        if isinstance(self.emp_misc_4, Unset):
            emp_misc_4 = UNSET
        else:
            emp_misc_4 = self.emp_misc_4

        emp_misc_5: None | str | Unset
        if isinstance(self.emp_misc_5, Unset):
            emp_misc_5 = UNSET
        else:
            emp_misc_5 = self.emp_misc_5

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if name is not UNSET:
            field_dict["Name"] = name
        if name_first is not UNSET:
            field_dict["NameFirst"] = name_first
        if name_middle is not UNSET:
            field_dict["NameMiddle"] = name_middle
        if name_last is not UNSET:
            field_dict["NameLast"] = name_last
        if name_nick is not UNSET:
            field_dict["NameNick"] = name_nick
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
        if phone_1 is not UNSET:
            field_dict["Phone1"] = phone_1
        if phone_2 is not UNSET:
            field_dict["Phone2"] = phone_2
        if email is not UNSET:
            field_dict["Email"] = email
        if ssn is not UNSET:
            field_dict["Ssn"] = ssn
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if tel_id is not UNSET:
            field_dict["TelId"] = tel_id
        if hierarchy is not UNSET:
            field_dict["Hierarchy"] = hierarchy
        if role is not UNSET:
            field_dict["Role"] = role
        if dept is not UNSET:
            field_dict["Dept"] = dept
        if title is not UNSET:
            field_dict["Title"] = title
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if password is not UNSET:
            field_dict["Password"] = password
        if inc_shop_floor is not UNSET:
            field_dict["IncShopFloor"] = inc_shop_floor
        if amt_cost_hrs_shop_reg is not UNSET:
            field_dict["AmtCostHrsShopReg"] = amt_cost_hrs_shop_reg
        if amt_cost_hrs_shop_ovr is not UNSET:
            field_dict["AmtCostHrsShopOvr"] = amt_cost_hrs_shop_ovr
        if amt_cost_hrs_shop_dbl is not UNSET:
            field_dict["AmtCostHrsShopDbl"] = amt_cost_hrs_shop_dbl
        if amt_cost_hrs_road_reg is not UNSET:
            field_dict["AmtCostHrsRoadReg"] = amt_cost_hrs_road_reg
        if amt_cost_hrs_road_ovr is not UNSET:
            field_dict["AmtCostHrsRoadOvr"] = amt_cost_hrs_road_ovr
        if amt_cost_hrs_road_dbl is not UNSET:
            field_dict["AmtCostHrsRoadDbl"] = amt_cost_hrs_road_dbl
        if dsb_typ_id is not UNSET:
            field_dict["DsbTypId"] = dsb_typ_id
        if mem_typ_id is not UNSET:
            field_dict["MemTypId"] = mem_typ_id
        if rec_typ_id is not UNSET:
            field_dict["RecTypId"] = rec_typ_id
        if date_hire is not UNSET:
            field_dict["DateHire"] = date_hire
        if date_term is not UNSET:
            field_dict["DateTerm"] = date_term
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if emp_misc_1 is not UNSET:
            field_dict["EmpMisc1"] = emp_misc_1
        if emp_misc_2 is not UNSET:
            field_dict["EmpMisc2"] = emp_misc_2
        if emp_misc_3 is not UNSET:
            field_dict["EmpMisc3"] = emp_misc_3
        if emp_misc_4 is not UNSET:
            field_dict["EmpMisc4"] = emp_misc_4
        if emp_misc_5 is not UNSET:
            field_dict["EmpMisc5"] = emp_misc_5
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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_name_first(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_first = _parse_name_first(d.pop("NameFirst", UNSET))

        def _parse_name_middle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_middle = _parse_name_middle(d.pop("NameMiddle", UNSET))

        def _parse_name_last(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_last = _parse_name_last(d.pop("NameLast", UNSET))

        def _parse_name_nick(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_nick = _parse_name_nick(d.pop("NameNick", UNSET))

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

        def _parse_phone_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_1 = _parse_phone_1(d.pop("Phone1", UNSET))

        def _parse_phone_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_2 = _parse_phone_2(d.pop("Phone2", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("Email", UNSET))

        def _parse_ssn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssn = _parse_ssn(d.pop("Ssn", UNSET))

        def _parse_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ = _parse_typ(d.pop("Typ", UNSET))

        def _parse_tel_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tel_id = _parse_tel_id(d.pop("TelId", UNSET))

        def _parse_hierarchy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hierarchy = _parse_hierarchy(d.pop("Hierarchy", UNSET))

        role = d.pop("Role", UNSET)

        def _parse_dept(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dept = _parse_dept(d.pop("Dept", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("Title", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("Password", UNSET))

        inc_shop_floor = d.pop("IncShopFloor", UNSET)

        amt_cost_hrs_shop_reg = d.pop("AmtCostHrsShopReg", UNSET)

        amt_cost_hrs_shop_ovr = d.pop("AmtCostHrsShopOvr", UNSET)

        amt_cost_hrs_shop_dbl = d.pop("AmtCostHrsShopDbl", UNSET)

        amt_cost_hrs_road_reg = d.pop("AmtCostHrsRoadReg", UNSET)

        amt_cost_hrs_road_ovr = d.pop("AmtCostHrsRoadOvr", UNSET)

        amt_cost_hrs_road_dbl = d.pop("AmtCostHrsRoadDbl", UNSET)

        def _parse_dsb_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dsb_typ_id = _parse_dsb_typ_id(d.pop("DsbTypId", UNSET))

        def _parse_mem_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mem_typ_id = _parse_mem_typ_id(d.pop("MemTypId", UNSET))

        def _parse_rec_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rec_typ_id = _parse_rec_typ_id(d.pop("RecTypId", UNSET))

        _date_hire = d.pop("DateHire", UNSET)
        date_hire: datetime.datetime | Unset
        if isinstance(_date_hire, Unset):
            date_hire = UNSET
        else:
            date_hire = isoparse(_date_hire)

        _date_term = d.pop("DateTerm", UNSET)
        date_term: datetime.datetime | Unset
        if isinstance(_date_term, Unset):
            date_term = UNSET
        else:
            date_term = isoparse(_date_term)

        inactive = d.pop("Inactive", UNSET)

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

        def _parse_emp_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_1 = _parse_emp_misc_1(d.pop("EmpMisc1", UNSET))

        def _parse_emp_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_2 = _parse_emp_misc_2(d.pop("EmpMisc2", UNSET))

        def _parse_emp_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_3 = _parse_emp_misc_3(d.pop("EmpMisc3", UNSET))

        def _parse_emp_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_4 = _parse_emp_misc_4(d.pop("EmpMisc4", UNSET))

        def _parse_emp_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_misc_5 = _parse_emp_misc_5(d.pop("EmpMisc5", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        coemp = cls(
            id=id,
            name=name,
            name_first=name_first,
            name_middle=name_middle,
            name_last=name_last,
            name_nick=name_nick,
            addr_1=addr_1,
            addr_2=addr_2,
            city=city,
            county=county,
            state=state,
            post=post,
            country=country,
            phone_1=phone_1,
            phone_2=phone_2,
            email=email,
            ssn=ssn,
            typ=typ,
            tel_id=tel_id,
            hierarchy=hierarchy,
            role=role,
            dept=dept,
            title=title,
            brn_id=brn_id,
            password=password,
            inc_shop_floor=inc_shop_floor,
            amt_cost_hrs_shop_reg=amt_cost_hrs_shop_reg,
            amt_cost_hrs_shop_ovr=amt_cost_hrs_shop_ovr,
            amt_cost_hrs_shop_dbl=amt_cost_hrs_shop_dbl,
            amt_cost_hrs_road_reg=amt_cost_hrs_road_reg,
            amt_cost_hrs_road_ovr=amt_cost_hrs_road_ovr,
            amt_cost_hrs_road_dbl=amt_cost_hrs_road_dbl,
            dsb_typ_id=dsb_typ_id,
            mem_typ_id=mem_typ_id,
            rec_typ_id=rec_typ_id,
            date_hire=date_hire,
            date_term=date_term,
            inactive=inactive,
            date_create=date_create,
            date_update=date_update,
            emp_misc_1=emp_misc_1,
            emp_misc_2=emp_misc_2,
            emp_misc_3=emp_misc_3,
            emp_misc_4=emp_misc_4,
            emp_misc_5=emp_misc_5,
            ts=ts,
        )

        return coemp

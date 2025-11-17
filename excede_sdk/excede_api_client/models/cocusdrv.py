from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCUSDRV")


@_attrs_define
class COCUSDRV:
    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    addr_1: None | str | Unset = UNSET
    addr_2: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    county: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    post: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    ssn: None | str | Unset = UNSET
    date_birth: datetime.datetime | Unset = UNSET
    dmv_state: None | str | Unset = UNSET
    dmv_license: None | str | Unset = UNSET
    dmv_license_typ: int | Unset = UNSET
    date_dmv_license_expire: datetime.datetime | Unset = UNSET
    dot_medical_nbr: None | str | Unset = UNSET
    date_dot_medical_nbr_expire: datetime.datetime | None | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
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

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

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

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        ssn: None | str | Unset
        if isinstance(self.ssn, Unset):
            ssn = UNSET
        else:
            ssn = self.ssn

        date_birth: str | Unset = UNSET
        if not isinstance(self.date_birth, Unset):
            date_birth = self.date_birth.isoformat()

        dmv_state: None | str | Unset
        if isinstance(self.dmv_state, Unset):
            dmv_state = UNSET
        else:
            dmv_state = self.dmv_state

        dmv_license: None | str | Unset
        if isinstance(self.dmv_license, Unset):
            dmv_license = UNSET
        else:
            dmv_license = self.dmv_license

        dmv_license_typ = self.dmv_license_typ

        date_dmv_license_expire: str | Unset = UNSET
        if not isinstance(self.date_dmv_license_expire, Unset):
            date_dmv_license_expire = self.date_dmv_license_expire.isoformat()

        dot_medical_nbr: None | str | Unset
        if isinstance(self.dot_medical_nbr, Unset):
            dot_medical_nbr = UNSET
        else:
            dot_medical_nbr = self.dot_medical_nbr

        date_dot_medical_nbr_expire: None | str | Unset
        if isinstance(self.date_dot_medical_nbr_expire, Unset):
            date_dot_medical_nbr_expire = UNSET
        elif isinstance(self.date_dot_medical_nbr_expire, datetime.datetime):
            date_dot_medical_nbr_expire = self.date_dot_medical_nbr_expire.isoformat()
        else:
            date_dot_medical_nbr_expire = self.date_dot_medical_nbr_expire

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
        if name is not UNSET:
            field_dict["Name"] = name
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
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
        if phone is not UNSET:
            field_dict["Phone"] = phone
        if ssn is not UNSET:
            field_dict["Ssn"] = ssn
        if date_birth is not UNSET:
            field_dict["DateBirth"] = date_birth
        if dmv_state is not UNSET:
            field_dict["DMVState"] = dmv_state
        if dmv_license is not UNSET:
            field_dict["DMVLicense"] = dmv_license
        if dmv_license_typ is not UNSET:
            field_dict["DMVLicenseTyp"] = dmv_license_typ
        if date_dmv_license_expire is not UNSET:
            field_dict["DateDMVLicenseExpire"] = date_dmv_license_expire
        if dot_medical_nbr is not UNSET:
            field_dict["DOTMedicalNbr"] = dot_medical_nbr
        if date_dot_medical_nbr_expire is not UNSET:
            field_dict["DateDOTMedicalNbrExpire"] = date_dot_medical_nbr_expire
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

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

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

        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("Phone", UNSET))

        def _parse_ssn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssn = _parse_ssn(d.pop("Ssn", UNSET))

        _date_birth = d.pop("DateBirth", UNSET)
        date_birth: datetime.datetime | Unset
        if isinstance(_date_birth, Unset):
            date_birth = UNSET
        else:
            date_birth = isoparse(_date_birth)

        def _parse_dmv_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dmv_state = _parse_dmv_state(d.pop("DMVState", UNSET))

        def _parse_dmv_license(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dmv_license = _parse_dmv_license(d.pop("DMVLicense", UNSET))

        dmv_license_typ = d.pop("DMVLicenseTyp", UNSET)

        _date_dmv_license_expire = d.pop("DateDMVLicenseExpire", UNSET)
        date_dmv_license_expire: datetime.datetime | Unset
        if isinstance(_date_dmv_license_expire, Unset):
            date_dmv_license_expire = UNSET
        else:
            date_dmv_license_expire = isoparse(_date_dmv_license_expire)

        def _parse_dot_medical_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dot_medical_nbr = _parse_dot_medical_nbr(d.pop("DOTMedicalNbr", UNSET))

        def _parse_date_dot_medical_nbr_expire(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_dot_medical_nbr_expire_type_0 = isoparse(data)

                return date_dot_medical_nbr_expire_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_dot_medical_nbr_expire = _parse_date_dot_medical_nbr_expire(d.pop("DateDOTMedicalNbrExpire", UNSET))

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

        cocusdrv = cls(
            id=id,
            name=name,
            cus_id=cus_id,
            addr_1=addr_1,
            addr_2=addr_2,
            city=city,
            county=county,
            state=state,
            post=post,
            phone=phone,
            ssn=ssn,
            date_birth=date_birth,
            dmv_state=dmv_state,
            dmv_license=dmv_license,
            dmv_license_typ=dmv_license_typ,
            date_dmv_license_expire=date_dmv_license_expire,
            dot_medical_nbr=dot_medical_nbr,
            date_dot_medical_nbr_expire=date_dot_medical_nbr_expire,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return cocusdrv

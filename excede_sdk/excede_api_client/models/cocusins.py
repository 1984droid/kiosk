from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCUSINS")


@_attrs_define
class COCUSINS:
    id: int | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    liab_policy: bool | Unset = UNSET
    coll_policy: bool | Unset = UNSET
    comp_policy: bool | Unset = UNSET
    pol_nbr: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    co_name: None | str | Unset = UNSET
    co_phone: None | str | Unset = UNSET
    co_phone_ext: None | str | Unset = UNSET
    date_effect: datetime.datetime | None | Unset = UNSET
    date_expire: datetime.datetime | None | Unset = UNSET
    cert_typ: int | Unset = UNSET
    inactive: bool | Unset = UNSET
    amt_coverage: float | Unset = UNSET
    amt_deductible: float | Unset = UNSET
    agency_name: None | str | Unset = UNSET
    agent_name: None | str | Unset = UNSET
    phone_work: None | str | Unset = UNSET
    phone_work_ext: None | str | Unset = UNSET
    phone_other: None | str | Unset = UNSET
    phone_other_ext: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_id_create: None | str | Unset = UNSET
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

        liab_policy = self.liab_policy

        coll_policy = self.coll_policy

        comp_policy = self.comp_policy

        pol_nbr: None | str | Unset
        if isinstance(self.pol_nbr, Unset):
            pol_nbr = UNSET
        else:
            pol_nbr = self.pol_nbr

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        co_name: None | str | Unset
        if isinstance(self.co_name, Unset):
            co_name = UNSET
        else:
            co_name = self.co_name

        co_phone: None | str | Unset
        if isinstance(self.co_phone, Unset):
            co_phone = UNSET
        else:
            co_phone = self.co_phone

        co_phone_ext: None | str | Unset
        if isinstance(self.co_phone_ext, Unset):
            co_phone_ext = UNSET
        else:
            co_phone_ext = self.co_phone_ext

        date_effect: None | str | Unset
        if isinstance(self.date_effect, Unset):
            date_effect = UNSET
        elif isinstance(self.date_effect, datetime.datetime):
            date_effect = self.date_effect.isoformat()
        else:
            date_effect = self.date_effect

        date_expire: None | str | Unset
        if isinstance(self.date_expire, Unset):
            date_expire = UNSET
        elif isinstance(self.date_expire, datetime.datetime):
            date_expire = self.date_expire.isoformat()
        else:
            date_expire = self.date_expire

        cert_typ = self.cert_typ

        inactive = self.inactive

        amt_coverage = self.amt_coverage

        amt_deductible = self.amt_deductible

        agency_name: None | str | Unset
        if isinstance(self.agency_name, Unset):
            agency_name = UNSET
        else:
            agency_name = self.agency_name

        agent_name: None | str | Unset
        if isinstance(self.agent_name, Unset):
            agent_name = UNSET
        else:
            agent_name = self.agent_name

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

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        emp_id_create: None | str | Unset
        if isinstance(self.emp_id_create, Unset):
            emp_id_create = UNSET
        else:
            emp_id_create = self.emp_id_create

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
        if liab_policy is not UNSET:
            field_dict["LiabPolicy"] = liab_policy
        if coll_policy is not UNSET:
            field_dict["CollPolicy"] = coll_policy
        if comp_policy is not UNSET:
            field_dict["CompPolicy"] = comp_policy
        if pol_nbr is not UNSET:
            field_dict["PolNbr"] = pol_nbr
        if des is not UNSET:
            field_dict["Des"] = des
        if co_name is not UNSET:
            field_dict["CoName"] = co_name
        if co_phone is not UNSET:
            field_dict["CoPhone"] = co_phone
        if co_phone_ext is not UNSET:
            field_dict["CoPhoneExt"] = co_phone_ext
        if date_effect is not UNSET:
            field_dict["DateEffect"] = date_effect
        if date_expire is not UNSET:
            field_dict["DateExpire"] = date_expire
        if cert_typ is not UNSET:
            field_dict["CertTyp"] = cert_typ
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if amt_coverage is not UNSET:
            field_dict["AmtCoverage"] = amt_coverage
        if amt_deductible is not UNSET:
            field_dict["AmtDeductible"] = amt_deductible
        if agency_name is not UNSET:
            field_dict["AgencyName"] = agency_name
        if agent_name is not UNSET:
            field_dict["AgentName"] = agent_name
        if phone_work is not UNSET:
            field_dict["PhoneWork"] = phone_work
        if phone_work_ext is not UNSET:
            field_dict["PhoneWorkExt"] = phone_work_ext
        if phone_other is not UNSET:
            field_dict["PhoneOther"] = phone_other
        if phone_other_ext is not UNSET:
            field_dict["PhoneOtherExt"] = phone_other_ext
        if email is not UNSET:
            field_dict["Email"] = email
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_id_create is not UNSET:
            field_dict["EmpIdCreate"] = emp_id_create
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

        liab_policy = d.pop("LiabPolicy", UNSET)

        coll_policy = d.pop("CollPolicy", UNSET)

        comp_policy = d.pop("CompPolicy", UNSET)

        def _parse_pol_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pol_nbr = _parse_pol_nbr(d.pop("PolNbr", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_co_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        co_name = _parse_co_name(d.pop("CoName", UNSET))

        def _parse_co_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        co_phone = _parse_co_phone(d.pop("CoPhone", UNSET))

        def _parse_co_phone_ext(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        co_phone_ext = _parse_co_phone_ext(d.pop("CoPhoneExt", UNSET))

        def _parse_date_effect(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_effect_type_0 = isoparse(data)

                return date_effect_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_effect = _parse_date_effect(d.pop("DateEffect", UNSET))

        def _parse_date_expire(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_expire_type_0 = isoparse(data)

                return date_expire_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_expire = _parse_date_expire(d.pop("DateExpire", UNSET))

        cert_typ = d.pop("CertTyp", UNSET)

        inactive = d.pop("Inactive", UNSET)

        amt_coverage = d.pop("AmtCoverage", UNSET)

        amt_deductible = d.pop("AmtDeductible", UNSET)

        def _parse_agency_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agency_name = _parse_agency_name(d.pop("AgencyName", UNSET))

        def _parse_agent_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_name = _parse_agent_name(d.pop("AgentName", UNSET))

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

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("Email", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_emp_id_create(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_create = _parse_emp_id_create(d.pop("EmpIdCreate", UNSET))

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

        cocusins = cls(
            id=id,
            cus_id=cus_id,
            liab_policy=liab_policy,
            coll_policy=coll_policy,
            comp_policy=comp_policy,
            pol_nbr=pol_nbr,
            des=des,
            co_name=co_name,
            co_phone=co_phone,
            co_phone_ext=co_phone_ext,
            date_effect=date_effect,
            date_expire=date_expire,
            cert_typ=cert_typ,
            inactive=inactive,
            amt_coverage=amt_coverage,
            amt_deductible=amt_deductible,
            agency_name=agency_name,
            agent_name=agent_name,
            phone_work=phone_work,
            phone_work_ext=phone_work_ext,
            phone_other=phone_other,
            phone_other_ext=phone_other_ext,
            email=email,
            emp_id=emp_id,
            emp_id_create=emp_id_create,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return cocusins

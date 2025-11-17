from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COAPT")


@_attrs_define
class COAPT:
    id: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    typ: int | Unset = UNSET
    status: int | Unset = UNSET
    date_apt: datetime.datetime | Unset = UNSET
    subject: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    amt_expense: float | Unset = UNSET
    des_expense: None | str | Unset = UNSET
    odom_beg: int | Unset = UNSET
    odom_contact: int | Unset = UNSET
    odom_end: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        typ = self.typ

        status = self.status

        date_apt: str | Unset = UNSET
        if not isinstance(self.date_apt, Unset):
            date_apt = self.date_apt.isoformat()

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        amt_expense = self.amt_expense

        des_expense: None | str | Unset
        if isinstance(self.des_expense, Unset):
            des_expense = UNSET
        else:
            des_expense = self.des_expense

        odom_beg = self.odom_beg

        odom_contact = self.odom_contact

        odom_end = self.odom_end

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
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if status is not UNSET:
            field_dict["Status"] = status
        if date_apt is not UNSET:
            field_dict["DateApt"] = date_apt
        if subject is not UNSET:
            field_dict["Subject"] = subject
        if des is not UNSET:
            field_dict["Des"] = des
        if amt_expense is not UNSET:
            field_dict["AmtExpense"] = amt_expense
        if des_expense is not UNSET:
            field_dict["DesExpense"] = des_expense
        if odom_beg is not UNSET:
            field_dict["OdomBeg"] = odom_beg
        if odom_contact is not UNSET:
            field_dict["OdomContact"] = odom_contact
        if odom_end is not UNSET:
            field_dict["OdomEnd"] = odom_end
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

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        typ = d.pop("Typ", UNSET)

        status = d.pop("Status", UNSET)

        _date_apt = d.pop("DateApt", UNSET)
        date_apt: datetime.datetime | Unset
        if isinstance(_date_apt, Unset):
            date_apt = UNSET
        else:
            date_apt = isoparse(_date_apt)

        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("Subject", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        amt_expense = d.pop("AmtExpense", UNSET)

        def _parse_des_expense(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des_expense = _parse_des_expense(d.pop("DesExpense", UNSET))

        odom_beg = d.pop("OdomBeg", UNSET)

        odom_contact = d.pop("OdomContact", UNSET)

        odom_end = d.pop("OdomEnd", UNSET)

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

        coapt = cls(
            id=id,
            emp_id=emp_id,
            cus_id=cus_id,
            typ=typ,
            status=status,
            date_apt=date_apt,
            subject=subject,
            des=des,
            amt_expense=amt_expense,
            des_expense=des_expense,
            odom_beg=odom_beg,
            odom_contact=odom_contact,
            odom_end=odom_end,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return coapt

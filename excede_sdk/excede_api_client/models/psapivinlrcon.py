from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIVINLRCON")


@_attrs_define
class PSAPIVINLRCON:
    con_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    cus_phone: None | str | Unset = UNSET
    date_prev: datetime.datetime | Unset = UNSET
    date_return: datetime.datetime | Unset = UNSET
    amt_total_bill: float | None | Unset = UNSET
    count_total_days: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        con_id: None | str | Unset
        if isinstance(self.con_id, Unset):
            con_id = UNSET
        else:
            con_id = self.con_id

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        cus_name: None | str | Unset
        if isinstance(self.cus_name, Unset):
            cus_name = UNSET
        else:
            cus_name = self.cus_name

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        cus_phone: None | str | Unset
        if isinstance(self.cus_phone, Unset):
            cus_phone = UNSET
        else:
            cus_phone = self.cus_phone

        date_prev: str | Unset = UNSET
        if not isinstance(self.date_prev, Unset):
            date_prev = self.date_prev.isoformat()

        date_return: str | Unset = UNSET
        if not isinstance(self.date_return, Unset):
            date_return = self.date_return.isoformat()

        amt_total_bill: float | None | Unset
        if isinstance(self.amt_total_bill, Unset):
            amt_total_bill = UNSET
        else:
            amt_total_bill = self.amt_total_bill

        count_total_days = self.count_total_days

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if con_id is not UNSET:
            field_dict["ConId"] = con_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if email is not UNSET:
            field_dict["Email"] = email
        if cus_phone is not UNSET:
            field_dict["CusPhone"] = cus_phone
        if date_prev is not UNSET:
            field_dict["DatePrev"] = date_prev
        if date_return is not UNSET:
            field_dict["DateReturn"] = date_return
        if amt_total_bill is not UNSET:
            field_dict["AmtTotalBill"] = amt_total_bill
        if count_total_days is not UNSET:
            field_dict["CountTotalDays"] = count_total_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_con_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_id = _parse_con_id(d.pop("ConId", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_cus_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name = _parse_cus_name(d.pop("CusName", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("Email", UNSET))

        def _parse_cus_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_phone = _parse_cus_phone(d.pop("CusPhone", UNSET))

        _date_prev = d.pop("DatePrev", UNSET)
        date_prev: datetime.datetime | Unset
        if isinstance(_date_prev, Unset):
            date_prev = UNSET
        else:
            date_prev = isoparse(_date_prev)

        _date_return = d.pop("DateReturn", UNSET)
        date_return: datetime.datetime | Unset
        if isinstance(_date_return, Unset):
            date_return = UNSET
        else:
            date_return = isoparse(_date_return)

        def _parse_amt_total_bill(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_total_bill = _parse_amt_total_bill(d.pop("AmtTotalBill", UNSET))

        count_total_days = d.pop("CountTotalDays", UNSET)

        psapivinlrcon = cls(
            con_id=con_id,
            unt_id=unt_id,
            cus_name=cus_name,
            email=email,
            cus_phone=cus_phone,
            date_prev=date_prev,
            date_return=date_return,
            amt_total_bill=amt_total_bill,
            count_total_days=count_total_days,
        )

        return psapivinlrcon

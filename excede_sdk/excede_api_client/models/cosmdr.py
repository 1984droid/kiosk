from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COSMDR")


@_attrs_define
class COSMDR:
    id: int | Unset = UNSET
    date_call: datetime.datetime | Unset = UNSET
    tel_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    duration: int | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    phone: None | str | Unset = UNSET
    station: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        date_call: str | Unset = UNSET
        if not isinstance(self.date_call, Unset):
            date_call = self.date_call.isoformat()

        tel_id: None | str | Unset
        if isinstance(self.tel_id, Unset):
            tel_id = UNSET
        else:
            tel_id = self.tel_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        duration = self.duration

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        station = self.station

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if date_call is not UNSET:
            field_dict["DateCall"] = date_call
        if tel_id is not UNSET:
            field_dict["TelId"] = tel_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if duration is not UNSET:
            field_dict["Duration"] = duration
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if phone is not UNSET:
            field_dict["Phone"] = phone
        if station is not UNSET:
            field_dict["Station"] = station
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        _date_call = d.pop("DateCall", UNSET)
        date_call: datetime.datetime | Unset
        if isinstance(_date_call, Unset):
            date_call = UNSET
        else:
            date_call = isoparse(_date_call)

        def _parse_tel_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tel_id = _parse_tel_id(d.pop("TelId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        duration = d.pop("Duration", UNSET)

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("Phone", UNSET))

        station = d.pop("Station", UNSET)

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cosmdr = cls(
            id=id,
            date_call=date_call,
            tel_id=tel_id,
            emp_id=emp_id,
            brn_id=brn_id,
            duration=duration,
            cus_id=cus_id,
            phone=phone,
            station=station,
            date_create=date_create,
            ts=ts,
        )

        return cosmdr

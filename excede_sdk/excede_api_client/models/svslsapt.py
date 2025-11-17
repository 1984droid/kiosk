from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVSLSAPT")


@_attrs_define
class SVSLSAPT:
    id: int | Unset = UNSET
    date_apt: datetime.datetime | Unset = UNSET
    emp_id_apt: None | str | Unset = UNSET
    status: int | Unset = UNSET
    hrs_flat: float | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    cus_phone: None | str | Unset = UNSET
    vehicle_make: None | str | Unset = UNSET
    vehicle_model: None | str | Unset = UNSET
    vehicle_model_year: None | str | Unset = UNSET
    odom: int | Unset = UNSET
    dmv_license: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        date_apt: str | Unset = UNSET
        if not isinstance(self.date_apt, Unset):
            date_apt = self.date_apt.isoformat()

        emp_id_apt: None | str | Unset
        if isinstance(self.emp_id_apt, Unset):
            emp_id_apt = UNSET
        else:
            emp_id_apt = self.emp_id_apt

        status = self.status

        hrs_flat = self.hrs_flat

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        cus_name: None | str | Unset
        if isinstance(self.cus_name, Unset):
            cus_name = UNSET
        else:
            cus_name = self.cus_name

        cus_phone: None | str | Unset
        if isinstance(self.cus_phone, Unset):
            cus_phone = UNSET
        else:
            cus_phone = self.cus_phone

        vehicle_make: None | str | Unset
        if isinstance(self.vehicle_make, Unset):
            vehicle_make = UNSET
        else:
            vehicle_make = self.vehicle_make

        vehicle_model: None | str | Unset
        if isinstance(self.vehicle_model, Unset):
            vehicle_model = UNSET
        else:
            vehicle_model = self.vehicle_model

        vehicle_model_year: None | str | Unset
        if isinstance(self.vehicle_model_year, Unset):
            vehicle_model_year = UNSET
        else:
            vehicle_model_year = self.vehicle_model_year

        odom = self.odom

        dmv_license: None | str | Unset
        if isinstance(self.dmv_license, Unset):
            dmv_license = UNSET
        else:
            dmv_license = self.dmv_license

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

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
        if date_apt is not UNSET:
            field_dict["DateApt"] = date_apt
        if emp_id_apt is not UNSET:
            field_dict["EmpIdApt"] = emp_id_apt
        if status is not UNSET:
            field_dict["Status"] = status
        if hrs_flat is not UNSET:
            field_dict["HrsFlat"] = hrs_flat
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if des is not UNSET:
            field_dict["Des"] = des
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if cus_phone is not UNSET:
            field_dict["CusPhone"] = cus_phone
        if vehicle_make is not UNSET:
            field_dict["VehicleMake"] = vehicle_make
        if vehicle_model is not UNSET:
            field_dict["VehicleModel"] = vehicle_model
        if vehicle_model_year is not UNSET:
            field_dict["VehicleModelYear"] = vehicle_model_year
        if odom is not UNSET:
            field_dict["Odom"] = odom
        if dmv_license is not UNSET:
            field_dict["DMVLicense"] = dmv_license
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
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

        _date_apt = d.pop("DateApt", UNSET)
        date_apt: datetime.datetime | Unset
        if isinstance(_date_apt, Unset):
            date_apt = UNSET
        else:
            date_apt = isoparse(_date_apt)

        def _parse_emp_id_apt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_apt = _parse_emp_id_apt(d.pop("EmpIdApt", UNSET))

        status = d.pop("Status", UNSET)

        hrs_flat = d.pop("HrsFlat", UNSET)

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_cus_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name = _parse_cus_name(d.pop("CusName", UNSET))

        def _parse_cus_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_phone = _parse_cus_phone(d.pop("CusPhone", UNSET))

        def _parse_vehicle_make(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_make = _parse_vehicle_make(d.pop("VehicleMake", UNSET))

        def _parse_vehicle_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_model = _parse_vehicle_model(d.pop("VehicleModel", UNSET))

        def _parse_vehicle_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_model_year = _parse_vehicle_model_year(d.pop("VehicleModelYear", UNSET))

        odom = d.pop("Odom", UNSET)

        def _parse_dmv_license(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dmv_license = _parse_dmv_license(d.pop("DMVLicense", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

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

        svslsapt = cls(
            id=id,
            date_apt=date_apt,
            emp_id_apt=emp_id_apt,
            status=status,
            hrs_flat=hrs_flat,
            sls_id=sls_id,
            des=des,
            cus_name=cus_name,
            cus_phone=cus_phone,
            vehicle_make=vehicle_make,
            vehicle_model=vehicle_model,
            vehicle_model_year=vehicle_model_year,
            odom=odom,
            dmv_license=dmv_license,
            brn_id=brn_id,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return svslsapt

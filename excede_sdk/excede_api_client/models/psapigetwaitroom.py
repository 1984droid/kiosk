from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIGETWAITROOM")


@_attrs_define
class PSAPIGETWAITROOM:
    sls_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    fleet_unt_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    make: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    model_year: None | str | Unset = UNSET
    marketability: int | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    vin_description: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    date_promise: datetime.datetime | Unset = UNSET
    hrs: float | None | Unset = UNSET
    hrs_complete: float | None | Unset = UNSET
    emp_id_rev: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    sls_typ_description: None | str | Unset = UNSET
    comeback: int | Unset = UNSET
    priority: int | Unset = UNSET
    priority_level: int | None | Unset = UNSET
    priority_name: None | str | Unset = UNSET
    company: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        fleet_unt_id: None | str | Unset
        if isinstance(self.fleet_unt_id, Unset):
            fleet_unt_id = UNSET
        else:
            fleet_unt_id = self.fleet_unt_id

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        make: None | str | Unset
        if isinstance(self.make, Unset):
            make = UNSET
        else:
            make = self.make

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        model_year: None | str | Unset
        if isinstance(self.model_year, Unset):
            model_year = UNSET
        else:
            model_year = self.model_year

        marketability = self.marketability

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        vin_description: None | str | Unset
        if isinstance(self.vin_description, Unset):
            vin_description = UNSET
        else:
            vin_description = self.vin_description

        cus_name: None | str | Unset
        if isinstance(self.cus_name, Unset):
            cus_name = UNSET
        else:
            cus_name = self.cus_name

        date_promise: str | Unset = UNSET
        if not isinstance(self.date_promise, Unset):
            date_promise = self.date_promise.isoformat()

        hrs: float | None | Unset
        if isinstance(self.hrs, Unset):
            hrs = UNSET
        else:
            hrs = self.hrs

        hrs_complete: float | None | Unset
        if isinstance(self.hrs_complete, Unset):
            hrs_complete = UNSET
        else:
            hrs_complete = self.hrs_complete

        emp_id_rev: None | str | Unset
        if isinstance(self.emp_id_rev, Unset):
            emp_id_rev = UNSET
        else:
            emp_id_rev = self.emp_id_rev

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        sls_typ_description: None | str | Unset
        if isinstance(self.sls_typ_description, Unset):
            sls_typ_description = UNSET
        else:
            sls_typ_description = self.sls_typ_description

        comeback = self.comeback

        priority = self.priority

        priority_level: int | None | Unset
        if isinstance(self.priority_level, Unset):
            priority_level = UNSET
        else:
            priority_level = self.priority_level

        priority_name: None | str | Unset
        if isinstance(self.priority_name, Unset):
            priority_name = UNSET
        else:
            priority_name = self.priority_name

        company = self.company

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if fleet_unt_id is not UNSET:
            field_dict["FleetUntId"] = fleet_unt_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if make is not UNSET:
            field_dict["Make"] = make
        if model is not UNSET:
            field_dict["Model"] = model
        if model_year is not UNSET:
            field_dict["ModelYear"] = model_year
        if marketability is not UNSET:
            field_dict["Marketability"] = marketability
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if vin_description is not UNSET:
            field_dict["VinDescription"] = vin_description
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if date_promise is not UNSET:
            field_dict["DatePromise"] = date_promise
        if hrs is not UNSET:
            field_dict["Hrs"] = hrs
        if hrs_complete is not UNSET:
            field_dict["HrsComplete"] = hrs_complete
        if emp_id_rev is not UNSET:
            field_dict["EmpIdRev"] = emp_id_rev
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if sls_typ_description is not UNSET:
            field_dict["SlsTypDescription"] = sls_typ_description
        if comeback is not UNSET:
            field_dict["Comeback"] = comeback
        if priority is not UNSET:
            field_dict["Priority"] = priority
        if priority_level is not UNSET:
            field_dict["PriorityLevel"] = priority_level
        if priority_name is not UNSET:
            field_dict["PriorityName"] = priority_name
        if company is not UNSET:
            field_dict["Company"] = company

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_fleet_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet_unt_id = _parse_fleet_unt_id(d.pop("FleetUntId", UNSET))

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

        def _parse_make(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        make = _parse_make(d.pop("Make", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("Model", UNSET))

        def _parse_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_year = _parse_model_year(d.pop("ModelYear", UNSET))

        marketability = d.pop("Marketability", UNSET)

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_vin_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin_description = _parse_vin_description(d.pop("VinDescription", UNSET))

        def _parse_cus_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name = _parse_cus_name(d.pop("CusName", UNSET))

        _date_promise = d.pop("DatePromise", UNSET)
        date_promise: datetime.datetime | Unset
        if isinstance(_date_promise, Unset):
            date_promise = UNSET
        else:
            date_promise = isoparse(_date_promise)

        def _parse_hrs(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hrs = _parse_hrs(d.pop("Hrs", UNSET))

        def _parse_hrs_complete(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hrs_complete = _parse_hrs_complete(d.pop("HrsComplete", UNSET))

        def _parse_emp_id_rev(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_rev = _parse_emp_id_rev(d.pop("EmpIdRev", UNSET))

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        def _parse_sls_typ_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_description = _parse_sls_typ_description(d.pop("SlsTypDescription", UNSET))

        comeback = d.pop("Comeback", UNSET)

        priority = d.pop("Priority", UNSET)

        def _parse_priority_level(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        priority_level = _parse_priority_level(d.pop("PriorityLevel", UNSET))

        def _parse_priority_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        priority_name = _parse_priority_name(d.pop("PriorityName", UNSET))

        company = d.pop("Company", UNSET)

        psapigetwaitroom = cls(
            sls_id=sls_id,
            unt_id=unt_id,
            fleet_unt_id=fleet_unt_id,
            vin=vin,
            make=make,
            model=model,
            model_year=model_year,
            marketability=marketability,
            cus_id=cus_id,
            vin_description=vin_description,
            cus_name=cus_name,
            date_promise=date_promise,
            hrs=hrs,
            hrs_complete=hrs_complete,
            emp_id_rev=emp_id_rev,
            sls_typ_id=sls_typ_id,
            sls_typ_description=sls_typ_description,
            comeback=comeback,
            priority=priority,
            priority_level=priority_level,
            priority_name=priority_name,
            company=company,
        )

        return psapigetwaitroom

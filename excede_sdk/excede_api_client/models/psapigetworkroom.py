from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIGETWORKROOM")


@_attrs_define
class PSAPIGETWORKROOM:
    emp_id: None | str | Unset = UNSET
    name_nick: None | str | Unset = UNSET
    name_first: None | str | Unset = UNSET
    name_last: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    role: int | None | Unset = UNSET
    reviewing_employee_id: None | str | Unset = UNSET
    reviewing_employee_name: None | str | Unset = UNSET
    date_start: datetime.datetime | None | Unset = UNSET
    vehicle_description: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    fleet_unt_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    make: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    model_year: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    ops_id: int | None | Unset = UNSET
    job_id: None | str | Unset = UNSET
    sv_itm: None | str | Unset = UNSET
    service_sales_order_item_id: int | None | Unset = UNSET
    cus_name_1: None | str | Unset = UNSET
    hrs_flat: float | None | Unset = UNSET
    date_promise: datetime.datetime | None | Unset = UNSET
    date_promise_order: int | None | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    sls_typ_description: None | str | Unset = UNSET
    wait: int | None | Unset = UNSET
    comeback: int | None | Unset = UNSET
    priority_id: int | None | Unset = UNSET
    priority_level: int | None | Unset = UNSET
    priority_name: None | str | Unset = UNSET
    company: int | None | Unset = UNSET
    elapsed: float | None | Unset = UNSET
    total_actual_hrs: float | None | Unset = UNSET
    job_estimate_hours: float | None | Unset = UNSET
    is_punched_in_attendance: int | None | Unset = UNSET
    is_punched_in_break: int | None | Unset = UNSET
    parts_status: None | str | Unset = UNSET
    work_status: None | str | Unset = UNSET
    itm_des: None | str | Unset = UNSET
    mins_elapsed: int | None | Unset = UNSET
    ro_total: float | None | Unset = UNSET
    ro_estimate_hours: float | None | Unset = UNSET
    ro_target: float | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        name_nick: None | str | Unset
        if isinstance(self.name_nick, Unset):
            name_nick = UNSET
        else:
            name_nick = self.name_nick

        name_first: None | str | Unset
        if isinstance(self.name_first, Unset):
            name_first = UNSET
        else:
            name_first = self.name_first

        name_last: None | str | Unset
        if isinstance(self.name_last, Unset):
            name_last = UNSET
        else:
            name_last = self.name_last

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        role: int | None | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        reviewing_employee_id: None | str | Unset
        if isinstance(self.reviewing_employee_id, Unset):
            reviewing_employee_id = UNSET
        else:
            reviewing_employee_id = self.reviewing_employee_id

        reviewing_employee_name: None | str | Unset
        if isinstance(self.reviewing_employee_name, Unset):
            reviewing_employee_name = UNSET
        else:
            reviewing_employee_name = self.reviewing_employee_name

        date_start: None | str | Unset
        if isinstance(self.date_start, Unset):
            date_start = UNSET
        elif isinstance(self.date_start, datetime.datetime):
            date_start = self.date_start.isoformat()
        else:
            date_start = self.date_start

        vehicle_description: None | str | Unset
        if isinstance(self.vehicle_description, Unset):
            vehicle_description = UNSET
        else:
            vehicle_description = self.vehicle_description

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

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        cus_name: None | str | Unset
        if isinstance(self.cus_name, Unset):
            cus_name = UNSET
        else:
            cus_name = self.cus_name

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        ops_id: int | None | Unset
        if isinstance(self.ops_id, Unset):
            ops_id = UNSET
        else:
            ops_id = self.ops_id

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        else:
            job_id = self.job_id

        sv_itm: None | str | Unset
        if isinstance(self.sv_itm, Unset):
            sv_itm = UNSET
        else:
            sv_itm = self.sv_itm

        service_sales_order_item_id: int | None | Unset
        if isinstance(self.service_sales_order_item_id, Unset):
            service_sales_order_item_id = UNSET
        else:
            service_sales_order_item_id = self.service_sales_order_item_id

        cus_name_1: None | str | Unset
        if isinstance(self.cus_name_1, Unset):
            cus_name_1 = UNSET
        else:
            cus_name_1 = self.cus_name_1

        hrs_flat: float | None | Unset
        if isinstance(self.hrs_flat, Unset):
            hrs_flat = UNSET
        else:
            hrs_flat = self.hrs_flat

        date_promise: None | str | Unset
        if isinstance(self.date_promise, Unset):
            date_promise = UNSET
        elif isinstance(self.date_promise, datetime.datetime):
            date_promise = self.date_promise.isoformat()
        else:
            date_promise = self.date_promise

        date_promise_order: int | None | Unset
        if isinstance(self.date_promise_order, Unset):
            date_promise_order = UNSET
        else:
            date_promise_order = self.date_promise_order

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

        wait: int | None | Unset
        if isinstance(self.wait, Unset):
            wait = UNSET
        else:
            wait = self.wait

        comeback: int | None | Unset
        if isinstance(self.comeback, Unset):
            comeback = UNSET
        else:
            comeback = self.comeback

        priority_id: int | None | Unset
        if isinstance(self.priority_id, Unset):
            priority_id = UNSET
        else:
            priority_id = self.priority_id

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

        company: int | None | Unset
        if isinstance(self.company, Unset):
            company = UNSET
        else:
            company = self.company

        elapsed: float | None | Unset
        if isinstance(self.elapsed, Unset):
            elapsed = UNSET
        else:
            elapsed = self.elapsed

        total_actual_hrs: float | None | Unset
        if isinstance(self.total_actual_hrs, Unset):
            total_actual_hrs = UNSET
        else:
            total_actual_hrs = self.total_actual_hrs

        job_estimate_hours: float | None | Unset
        if isinstance(self.job_estimate_hours, Unset):
            job_estimate_hours = UNSET
        else:
            job_estimate_hours = self.job_estimate_hours

        is_punched_in_attendance: int | None | Unset
        if isinstance(self.is_punched_in_attendance, Unset):
            is_punched_in_attendance = UNSET
        else:
            is_punched_in_attendance = self.is_punched_in_attendance

        is_punched_in_break: int | None | Unset
        if isinstance(self.is_punched_in_break, Unset):
            is_punched_in_break = UNSET
        else:
            is_punched_in_break = self.is_punched_in_break

        parts_status: None | str | Unset
        if isinstance(self.parts_status, Unset):
            parts_status = UNSET
        else:
            parts_status = self.parts_status

        work_status: None | str | Unset
        if isinstance(self.work_status, Unset):
            work_status = UNSET
        else:
            work_status = self.work_status

        itm_des: None | str | Unset
        if isinstance(self.itm_des, Unset):
            itm_des = UNSET
        else:
            itm_des = self.itm_des

        mins_elapsed: int | None | Unset
        if isinstance(self.mins_elapsed, Unset):
            mins_elapsed = UNSET
        else:
            mins_elapsed = self.mins_elapsed

        ro_total: float | None | Unset
        if isinstance(self.ro_total, Unset):
            ro_total = UNSET
        else:
            ro_total = self.ro_total

        ro_estimate_hours: float | None | Unset
        if isinstance(self.ro_estimate_hours, Unset):
            ro_estimate_hours = UNSET
        else:
            ro_estimate_hours = self.ro_estimate_hours

        ro_target: float | None | Unset
        if isinstance(self.ro_target, Unset):
            ro_target = UNSET
        else:
            ro_target = self.ro_target

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if name_nick is not UNSET:
            field_dict["NameNick"] = name_nick
        if name_first is not UNSET:
            field_dict["NameFirst"] = name_first
        if name_last is not UNSET:
            field_dict["NameLast"] = name_last
        if name is not UNSET:
            field_dict["Name"] = name
        if role is not UNSET:
            field_dict["Role"] = role
        if reviewing_employee_id is not UNSET:
            field_dict["ReviewingEmployeeID"] = reviewing_employee_id
        if reviewing_employee_name is not UNSET:
            field_dict["ReviewingEmployeeName"] = reviewing_employee_name
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if vehicle_description is not UNSET:
            field_dict["VehicleDescription"] = vehicle_description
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
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if ops_id is not UNSET:
            field_dict["OpsId"] = ops_id
        if job_id is not UNSET:
            field_dict["JobId"] = job_id
        if sv_itm is not UNSET:
            field_dict["SvItm"] = sv_itm
        if service_sales_order_item_id is not UNSET:
            field_dict["ServiceSalesOrderItemID"] = service_sales_order_item_id
        if cus_name_1 is not UNSET:
            field_dict["CusName1"] = cus_name_1
        if hrs_flat is not UNSET:
            field_dict["HrsFlat"] = hrs_flat
        if date_promise is not UNSET:
            field_dict["DatePromise"] = date_promise
        if date_promise_order is not UNSET:
            field_dict["DatePromiseOrder"] = date_promise_order
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if sls_typ_description is not UNSET:
            field_dict["SlsTypDescription"] = sls_typ_description
        if wait is not UNSET:
            field_dict["Wait"] = wait
        if comeback is not UNSET:
            field_dict["Comeback"] = comeback
        if priority_id is not UNSET:
            field_dict["PriorityID"] = priority_id
        if priority_level is not UNSET:
            field_dict["PriorityLevel"] = priority_level
        if priority_name is not UNSET:
            field_dict["PriorityName"] = priority_name
        if company is not UNSET:
            field_dict["Company"] = company
        if elapsed is not UNSET:
            field_dict["Elapsed"] = elapsed
        if total_actual_hrs is not UNSET:
            field_dict["TotalActualHrs"] = total_actual_hrs
        if job_estimate_hours is not UNSET:
            field_dict["JobEstimateHours"] = job_estimate_hours
        if is_punched_in_attendance is not UNSET:
            field_dict["IsPunchedInAttendance"] = is_punched_in_attendance
        if is_punched_in_break is not UNSET:
            field_dict["IsPunchedInBreak"] = is_punched_in_break
        if parts_status is not UNSET:
            field_dict["PartsStatus"] = parts_status
        if work_status is not UNSET:
            field_dict["WorkStatus"] = work_status
        if itm_des is not UNSET:
            field_dict["ItmDes"] = itm_des
        if mins_elapsed is not UNSET:
            field_dict["MinsElapsed"] = mins_elapsed
        if ro_total is not UNSET:
            field_dict["ROTotal"] = ro_total
        if ro_estimate_hours is not UNSET:
            field_dict["ROEstimateHours"] = ro_estimate_hours
        if ro_target is not UNSET:
            field_dict["ROTarget"] = ro_target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_name_nick(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_nick = _parse_name_nick(d.pop("NameNick", UNSET))

        def _parse_name_first(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_first = _parse_name_first(d.pop("NameFirst", UNSET))

        def _parse_name_last(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_last = _parse_name_last(d.pop("NameLast", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_role(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        role = _parse_role(d.pop("Role", UNSET))

        def _parse_reviewing_employee_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reviewing_employee_id = _parse_reviewing_employee_id(d.pop("ReviewingEmployeeID", UNSET))

        def _parse_reviewing_employee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reviewing_employee_name = _parse_reviewing_employee_name(d.pop("ReviewingEmployeeName", UNSET))

        def _parse_date_start(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_start_type_0 = isoparse(data)

                return date_start_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_start = _parse_date_start(d.pop("DateStart", UNSET))

        def _parse_vehicle_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_description = _parse_vehicle_description(d.pop("VehicleDescription", UNSET))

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

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_cus_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name = _parse_cus_name(d.pop("CusName", UNSET))

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        def _parse_ops_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ops_id = _parse_ops_id(d.pop("OpsId", UNSET))

        def _parse_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_id = _parse_job_id(d.pop("JobId", UNSET))

        def _parse_sv_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sv_itm = _parse_sv_itm(d.pop("SvItm", UNSET))

        def _parse_service_sales_order_item_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        service_sales_order_item_id = _parse_service_sales_order_item_id(d.pop("ServiceSalesOrderItemID", UNSET))

        def _parse_cus_name_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name_1 = _parse_cus_name_1(d.pop("CusName1", UNSET))

        def _parse_hrs_flat(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hrs_flat = _parse_hrs_flat(d.pop("HrsFlat", UNSET))

        def _parse_date_promise(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_promise_type_0 = isoparse(data)

                return date_promise_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_promise = _parse_date_promise(d.pop("DatePromise", UNSET))

        def _parse_date_promise_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        date_promise_order = _parse_date_promise_order(d.pop("DatePromiseOrder", UNSET))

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

        def _parse_wait(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        wait = _parse_wait(d.pop("Wait", UNSET))

        def _parse_comeback(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        comeback = _parse_comeback(d.pop("Comeback", UNSET))

        def _parse_priority_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        priority_id = _parse_priority_id(d.pop("PriorityID", UNSET))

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

        def _parse_company(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        company = _parse_company(d.pop("Company", UNSET))

        def _parse_elapsed(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        elapsed = _parse_elapsed(d.pop("Elapsed", UNSET))

        def _parse_total_actual_hrs(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_actual_hrs = _parse_total_actual_hrs(d.pop("TotalActualHrs", UNSET))

        def _parse_job_estimate_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        job_estimate_hours = _parse_job_estimate_hours(d.pop("JobEstimateHours", UNSET))

        def _parse_is_punched_in_attendance(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        is_punched_in_attendance = _parse_is_punched_in_attendance(d.pop("IsPunchedInAttendance", UNSET))

        def _parse_is_punched_in_break(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        is_punched_in_break = _parse_is_punched_in_break(d.pop("IsPunchedInBreak", UNSET))

        def _parse_parts_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parts_status = _parse_parts_status(d.pop("PartsStatus", UNSET))

        def _parse_work_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        work_status = _parse_work_status(d.pop("WorkStatus", UNSET))

        def _parse_itm_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        itm_des = _parse_itm_des(d.pop("ItmDes", UNSET))

        def _parse_mins_elapsed(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mins_elapsed = _parse_mins_elapsed(d.pop("MinsElapsed", UNSET))

        def _parse_ro_total(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ro_total = _parse_ro_total(d.pop("ROTotal", UNSET))

        def _parse_ro_estimate_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ro_estimate_hours = _parse_ro_estimate_hours(d.pop("ROEstimateHours", UNSET))

        def _parse_ro_target(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        ro_target = _parse_ro_target(d.pop("ROTarget", UNSET))

        psapigetworkroom = cls(
            emp_id=emp_id,
            name_nick=name_nick,
            name_first=name_first,
            name_last=name_last,
            name=name,
            role=role,
            reviewing_employee_id=reviewing_employee_id,
            reviewing_employee_name=reviewing_employee_name,
            date_start=date_start,
            vehicle_description=vehicle_description,
            unt_id=unt_id,
            fleet_unt_id=fleet_unt_id,
            vin=vin,
            make=make,
            model=model,
            model_year=model_year,
            cus_id=cus_id,
            cus_name=cus_name,
            sls_id=sls_id,
            ops_id=ops_id,
            job_id=job_id,
            sv_itm=sv_itm,
            service_sales_order_item_id=service_sales_order_item_id,
            cus_name_1=cus_name_1,
            hrs_flat=hrs_flat,
            date_promise=date_promise,
            date_promise_order=date_promise_order,
            sls_typ_id=sls_typ_id,
            sls_typ_description=sls_typ_description,
            wait=wait,
            comeback=comeback,
            priority_id=priority_id,
            priority_level=priority_level,
            priority_name=priority_name,
            company=company,
            elapsed=elapsed,
            total_actual_hrs=total_actual_hrs,
            job_estimate_hours=job_estimate_hours,
            is_punched_in_attendance=is_punched_in_attendance,
            is_punched_in_break=is_punched_in_break,
            parts_status=parts_status,
            work_status=work_status,
            itm_des=itm_des,
            mins_elapsed=mins_elapsed,
            ro_total=ro_total,
            ro_estimate_hours=ro_estimate_hours,
            ro_target=ro_target,
        )

        return psapigetworkroom

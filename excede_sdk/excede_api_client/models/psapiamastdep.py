from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIAMASTDEP")


@_attrs_define
class PSAPIAMASTDEP:
    id: int | None | Unset = UNSET
    ast_id: None | str | Unset = UNSET
    ast_tag: None | str | Unset = UNSET
    serial_nbr: None | str | Unset = UNSET
    part_nbr: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    loc_id: None | str | Unset = UNSET
    location: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    branch: None | str | Unset = UNSET
    status: int | None | Unset = UNSET
    model: None | str | Unset = UNSET
    model_nbr: None | str | Unset = UNSET
    model_year: None | str | Unset = UNSET
    mfgr: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    date_in_service: datetime.datetime | None | Unset = UNSET
    date_retire: datetime.datetime | None | Unset = UNSET
    date_start: datetime.datetime | None | Unset = UNSET
    date_end: datetime.datetime | None | Unset = UNSET
    months: int | None | Unset = UNSET
    mo_in_service: int | None | Unset = UNSET
    useful_life: int | None | Unset = UNSET
    amt_cap_cost: float | None | Unset = UNSET
    amt_note: float | None | Unset = UNSET
    amt_salvage: float | None | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    department: None | str | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    mca_id_cr: None | str | Unset = UNSET
    mca_id_db: None | str | Unset = UNSET
    mo_depr: float | None | Unset = UNSET
    cap_cost: float | None | Unset = UNSET
    accum_depr: float | None | Unset = UNSET
    accum_depr_current_year: float | None | Unset = UNSET
    accum_depr_previous_years: float | None | Unset = UNSET
    book_value: float | None | Unset = UNSET
    am_typ: int | None | Unset = UNSET
    asset_typ: int | None | Unset = UNSET
    gl_parent_am_id: int | None | Unset = UNSET
    decline_percent: int | None | Unset = UNSET
    inactive: bool | None | Unset = UNSET
    am_ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        ast_id: None | str | Unset
        if isinstance(self.ast_id, Unset):
            ast_id = UNSET
        else:
            ast_id = self.ast_id

        ast_tag: None | str | Unset
        if isinstance(self.ast_tag, Unset):
            ast_tag = UNSET
        else:
            ast_tag = self.ast_tag

        serial_nbr: None | str | Unset
        if isinstance(self.serial_nbr, Unset):
            serial_nbr = UNSET
        else:
            serial_nbr = self.serial_nbr

        part_nbr: None | str | Unset
        if isinstance(self.part_nbr, Unset):
            part_nbr = UNSET
        else:
            part_nbr = self.part_nbr

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        loc_id: None | str | Unset
        if isinstance(self.loc_id, Unset):
            loc_id = UNSET
        else:
            loc_id = self.loc_id

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        branch: None | str | Unset
        if isinstance(self.branch, Unset):
            branch = UNSET
        else:
            branch = self.branch

        status: int | None | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        model_nbr: None | str | Unset
        if isinstance(self.model_nbr, Unset):
            model_nbr = UNSET
        else:
            model_nbr = self.model_nbr

        model_year: None | str | Unset
        if isinstance(self.model_year, Unset):
            model_year = UNSET
        else:
            model_year = self.model_year

        mfgr: None | str | Unset
        if isinstance(self.mfgr, Unset):
            mfgr = UNSET
        else:
            mfgr = self.mfgr

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        date_in_service: None | str | Unset
        if isinstance(self.date_in_service, Unset):
            date_in_service = UNSET
        elif isinstance(self.date_in_service, datetime.datetime):
            date_in_service = self.date_in_service.isoformat()
        else:
            date_in_service = self.date_in_service

        date_retire: None | str | Unset
        if isinstance(self.date_retire, Unset):
            date_retire = UNSET
        elif isinstance(self.date_retire, datetime.datetime):
            date_retire = self.date_retire.isoformat()
        else:
            date_retire = self.date_retire

        date_start: None | str | Unset
        if isinstance(self.date_start, Unset):
            date_start = UNSET
        elif isinstance(self.date_start, datetime.datetime):
            date_start = self.date_start.isoformat()
        else:
            date_start = self.date_start

        date_end: None | str | Unset
        if isinstance(self.date_end, Unset):
            date_end = UNSET
        elif isinstance(self.date_end, datetime.datetime):
            date_end = self.date_end.isoformat()
        else:
            date_end = self.date_end

        months: int | None | Unset
        if isinstance(self.months, Unset):
            months = UNSET
        else:
            months = self.months

        mo_in_service: int | None | Unset
        if isinstance(self.mo_in_service, Unset):
            mo_in_service = UNSET
        else:
            mo_in_service = self.mo_in_service

        useful_life: int | None | Unset
        if isinstance(self.useful_life, Unset):
            useful_life = UNSET
        else:
            useful_life = self.useful_life

        amt_cap_cost: float | None | Unset
        if isinstance(self.amt_cap_cost, Unset):
            amt_cap_cost = UNSET
        else:
            amt_cap_cost = self.amt_cap_cost

        amt_note: float | None | Unset
        if isinstance(self.amt_note, Unset):
            amt_note = UNSET
        else:
            amt_note = self.amt_note

        amt_salvage: float | None | Unset
        if isinstance(self.amt_salvage, Unset):
            amt_salvage = UNSET
        else:
            amt_salvage = self.amt_salvage

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        department: None | str | Unset
        if isinstance(self.department, Unset):
            department = UNSET
        else:
            department = self.department

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        mca_id_cr: None | str | Unset
        if isinstance(self.mca_id_cr, Unset):
            mca_id_cr = UNSET
        else:
            mca_id_cr = self.mca_id_cr

        mca_id_db: None | str | Unset
        if isinstance(self.mca_id_db, Unset):
            mca_id_db = UNSET
        else:
            mca_id_db = self.mca_id_db

        mo_depr: float | None | Unset
        if isinstance(self.mo_depr, Unset):
            mo_depr = UNSET
        else:
            mo_depr = self.mo_depr

        cap_cost: float | None | Unset
        if isinstance(self.cap_cost, Unset):
            cap_cost = UNSET
        else:
            cap_cost = self.cap_cost

        accum_depr: float | None | Unset
        if isinstance(self.accum_depr, Unset):
            accum_depr = UNSET
        else:
            accum_depr = self.accum_depr

        accum_depr_current_year: float | None | Unset
        if isinstance(self.accum_depr_current_year, Unset):
            accum_depr_current_year = UNSET
        else:
            accum_depr_current_year = self.accum_depr_current_year

        accum_depr_previous_years: float | None | Unset
        if isinstance(self.accum_depr_previous_years, Unset):
            accum_depr_previous_years = UNSET
        else:
            accum_depr_previous_years = self.accum_depr_previous_years

        book_value: float | None | Unset
        if isinstance(self.book_value, Unset):
            book_value = UNSET
        else:
            book_value = self.book_value

        am_typ: int | None | Unset
        if isinstance(self.am_typ, Unset):
            am_typ = UNSET
        else:
            am_typ = self.am_typ

        asset_typ: int | None | Unset
        if isinstance(self.asset_typ, Unset):
            asset_typ = UNSET
        else:
            asset_typ = self.asset_typ

        gl_parent_am_id: int | None | Unset
        if isinstance(self.gl_parent_am_id, Unset):
            gl_parent_am_id = UNSET
        else:
            gl_parent_am_id = self.gl_parent_am_id

        decline_percent: int | None | Unset
        if isinstance(self.decline_percent, Unset):
            decline_percent = UNSET
        else:
            decline_percent = self.decline_percent

        inactive: bool | None | Unset
        if isinstance(self.inactive, Unset):
            inactive = UNSET
        else:
            inactive = self.inactive

        am_ts: None | str | Unset
        if isinstance(self.am_ts, Unset):
            am_ts = UNSET
        else:
            am_ts = self.am_ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if ast_id is not UNSET:
            field_dict["AstId"] = ast_id
        if ast_tag is not UNSET:
            field_dict["AstTag"] = ast_tag
        if serial_nbr is not UNSET:
            field_dict["SerialNbr"] = serial_nbr
        if part_nbr is not UNSET:
            field_dict["PartNbr"] = part_nbr
        if type_ is not UNSET:
            field_dict["Type"] = type_
        if loc_id is not UNSET:
            field_dict["LocId"] = loc_id
        if location is not UNSET:
            field_dict["Location"] = location
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if branch is not UNSET:
            field_dict["Branch"] = branch
        if status is not UNSET:
            field_dict["Status"] = status
        if model is not UNSET:
            field_dict["Model"] = model
        if model_nbr is not UNSET:
            field_dict["ModelNbr"] = model_nbr
        if model_year is not UNSET:
            field_dict["ModelYear"] = model_year
        if mfgr is not UNSET:
            field_dict["Mfgr"] = mfgr
        if des is not UNSET:
            field_dict["Des"] = des
        if date_in_service is not UNSET:
            field_dict["DateInService"] = date_in_service
        if date_retire is not UNSET:
            field_dict["DateRetire"] = date_retire
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if date_end is not UNSET:
            field_dict["DateEnd"] = date_end
        if months is not UNSET:
            field_dict["Months"] = months
        if mo_in_service is not UNSET:
            field_dict["MoInService"] = mo_in_service
        if useful_life is not UNSET:
            field_dict["UsefulLife"] = useful_life
        if amt_cap_cost is not UNSET:
            field_dict["AmtCapCost"] = amt_cap_cost
        if amt_note is not UNSET:
            field_dict["AmtNote"] = amt_note
        if amt_salvage is not UNSET:
            field_dict["AmtSalvage"] = amt_salvage
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if department is not UNSET:
            field_dict["Department"] = department
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if mca_id_cr is not UNSET:
            field_dict["McaIdCr"] = mca_id_cr
        if mca_id_db is not UNSET:
            field_dict["McaIdDb"] = mca_id_db
        if mo_depr is not UNSET:
            field_dict["MoDepr"] = mo_depr
        if cap_cost is not UNSET:
            field_dict["CapCost"] = cap_cost
        if accum_depr is not UNSET:
            field_dict["AccumDepr"] = accum_depr
        if accum_depr_current_year is not UNSET:
            field_dict["AccumDeprCurrentYear"] = accum_depr_current_year
        if accum_depr_previous_years is not UNSET:
            field_dict["AccumDeprPreviousYears"] = accum_depr_previous_years
        if book_value is not UNSET:
            field_dict["BookValue"] = book_value
        if am_typ is not UNSET:
            field_dict["AmTyp"] = am_typ
        if asset_typ is not UNSET:
            field_dict["AssetTyp"] = asset_typ
        if gl_parent_am_id is not UNSET:
            field_dict["GlParentAmId"] = gl_parent_am_id
        if decline_percent is not UNSET:
            field_dict["DeclinePercent"] = decline_percent
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if am_ts is not UNSET:
            field_dict["AmTS"] = am_ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

        def _parse_ast_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_id = _parse_ast_id(d.pop("AstId", UNSET))

        def _parse_ast_tag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_tag = _parse_ast_tag(d.pop("AstTag", UNSET))

        def _parse_serial_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serial_nbr = _parse_serial_nbr(d.pop("SerialNbr", UNSET))

        def _parse_part_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        part_nbr = _parse_part_nbr(d.pop("PartNbr", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("Type", UNSET))

        def _parse_loc_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        loc_id = _parse_loc_id(d.pop("LocId", UNSET))

        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("Location", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_branch(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch = _parse_branch(d.pop("Branch", UNSET))

        def _parse_status(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        status = _parse_status(d.pop("Status", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("Model", UNSET))

        def _parse_model_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_nbr = _parse_model_nbr(d.pop("ModelNbr", UNSET))

        def _parse_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_year = _parse_model_year(d.pop("ModelYear", UNSET))

        def _parse_mfgr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mfgr = _parse_mfgr(d.pop("Mfgr", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_date_in_service(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_in_service_type_0 = isoparse(data)

                return date_in_service_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_in_service = _parse_date_in_service(d.pop("DateInService", UNSET))

        def _parse_date_retire(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_retire_type_0 = isoparse(data)

                return date_retire_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_retire = _parse_date_retire(d.pop("DateRetire", UNSET))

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

        def _parse_date_end(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_end_type_0 = isoparse(data)

                return date_end_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_end = _parse_date_end(d.pop("DateEnd", UNSET))

        def _parse_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        months = _parse_months(d.pop("Months", UNSET))

        def _parse_mo_in_service(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mo_in_service = _parse_mo_in_service(d.pop("MoInService", UNSET))

        def _parse_useful_life(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        useful_life = _parse_useful_life(d.pop("UsefulLife", UNSET))

        def _parse_amt_cap_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_cap_cost = _parse_amt_cap_cost(d.pop("AmtCapCost", UNSET))

        def _parse_amt_note(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_note = _parse_amt_note(d.pop("AmtNote", UNSET))

        def _parse_amt_salvage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_salvage = _parse_amt_salvage(d.pop("AmtSalvage", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_department(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        department = _parse_department(d.pop("Department", UNSET))

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_mca_id_cr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_cr = _parse_mca_id_cr(d.pop("McaIdCr", UNSET))

        def _parse_mca_id_db(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_db = _parse_mca_id_db(d.pop("McaIdDb", UNSET))

        def _parse_mo_depr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mo_depr = _parse_mo_depr(d.pop("MoDepr", UNSET))

        def _parse_cap_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cap_cost = _parse_cap_cost(d.pop("CapCost", UNSET))

        def _parse_accum_depr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        accum_depr = _parse_accum_depr(d.pop("AccumDepr", UNSET))

        def _parse_accum_depr_current_year(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        accum_depr_current_year = _parse_accum_depr_current_year(d.pop("AccumDeprCurrentYear", UNSET))

        def _parse_accum_depr_previous_years(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        accum_depr_previous_years = _parse_accum_depr_previous_years(d.pop("AccumDeprPreviousYears", UNSET))

        def _parse_book_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        book_value = _parse_book_value(d.pop("BookValue", UNSET))

        def _parse_am_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        am_typ = _parse_am_typ(d.pop("AmTyp", UNSET))

        def _parse_asset_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        asset_typ = _parse_asset_typ(d.pop("AssetTyp", UNSET))

        def _parse_gl_parent_am_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gl_parent_am_id = _parse_gl_parent_am_id(d.pop("GlParentAmId", UNSET))

        def _parse_decline_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decline_percent = _parse_decline_percent(d.pop("DeclinePercent", UNSET))

        def _parse_inactive(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        inactive = _parse_inactive(d.pop("Inactive", UNSET))

        def _parse_am_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        am_ts = _parse_am_ts(d.pop("AmTS", UNSET))

        psapiamastdep = cls(
            id=id,
            ast_id=ast_id,
            ast_tag=ast_tag,
            serial_nbr=serial_nbr,
            part_nbr=part_nbr,
            type_=type_,
            loc_id=loc_id,
            location=location,
            brn_id=brn_id,
            branch=branch,
            status=status,
            model=model,
            model_nbr=model_nbr,
            model_year=model_year,
            mfgr=mfgr,
            des=des,
            date_in_service=date_in_service,
            date_retire=date_retire,
            date_start=date_start,
            date_end=date_end,
            months=months,
            mo_in_service=mo_in_service,
            useful_life=useful_life,
            amt_cap_cost=amt_cap_cost,
            amt_note=amt_note,
            amt_salvage=amt_salvage,
            emp_id=emp_id,
            department=department,
            mca_id=mca_id,
            mca_id_cr=mca_id_cr,
            mca_id_db=mca_id_db,
            mo_depr=mo_depr,
            cap_cost=cap_cost,
            accum_depr=accum_depr,
            accum_depr_current_year=accum_depr_current_year,
            accum_depr_previous_years=accum_depr_previous_years,
            book_value=book_value,
            am_typ=am_typ,
            asset_typ=asset_typ,
            gl_parent_am_id=gl_parent_am_id,
            decline_percent=decline_percent,
            inactive=inactive,
            am_ts=am_ts,
        )

        return psapiamastdep

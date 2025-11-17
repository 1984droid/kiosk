from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVSLSOPS")


@_attrs_define
class SVSLSOPS:
    sls_id: None | str | Unset = UNSET
    ops_id: int | Unset = UNSET
    job_id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    condition: None | str | Unset = UNSET
    cause: None | str | Unset = UNSET
    correction: None | str | Unset = UNSET
    failed_prt_id: None | str | Unset = UNSET
    clm_nbr: None | str | Unset = UNSET
    amt_clm: float | Unset = UNSET
    use_job_prices: int | Unset = UNSET
    request: int | Unset = UNSET
    status: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_id_spn: None | str | Unset = UNSET
    amt_parts: float | Unset = UNSET
    amt_cost_parts: float | Unset = UNSET
    amt_labor: float | Unset = UNSET
    amt_cost_labor: float | Unset = UNSET
    amt_sublet: float | Unset = UNSET
    amt_cost_sublet: float | Unset = UNSET
    amt_misc: float | Unset = UNSET
    amt_cost_misc: float | Unset = UNSET
    amt_tax: float | Unset = UNSET
    amt_subtotal: float | Unset = UNSET
    date_expire: datetime.datetime | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    complete: int | Unset = UNSET
    not_id: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        ops_id = self.ops_id

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        else:
            job_id = self.job_id

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        condition: None | str | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        else:
            condition = self.condition

        cause: None | str | Unset
        if isinstance(self.cause, Unset):
            cause = UNSET
        else:
            cause = self.cause

        correction: None | str | Unset
        if isinstance(self.correction, Unset):
            correction = UNSET
        else:
            correction = self.correction

        failed_prt_id: None | str | Unset
        if isinstance(self.failed_prt_id, Unset):
            failed_prt_id = UNSET
        else:
            failed_prt_id = self.failed_prt_id

        clm_nbr: None | str | Unset
        if isinstance(self.clm_nbr, Unset):
            clm_nbr = UNSET
        else:
            clm_nbr = self.clm_nbr

        amt_clm = self.amt_clm

        use_job_prices = self.use_job_prices

        request = self.request

        status = self.status

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        emp_id_spn: None | str | Unset
        if isinstance(self.emp_id_spn, Unset):
            emp_id_spn = UNSET
        else:
            emp_id_spn = self.emp_id_spn

        amt_parts = self.amt_parts

        amt_cost_parts = self.amt_cost_parts

        amt_labor = self.amt_labor

        amt_cost_labor = self.amt_cost_labor

        amt_sublet = self.amt_sublet

        amt_cost_sublet = self.amt_cost_sublet

        amt_misc = self.amt_misc

        amt_cost_misc = self.amt_cost_misc

        amt_tax = self.amt_tax

        amt_subtotal = self.amt_subtotal

        date_expire: str | Unset = UNSET
        if not isinstance(self.date_expire, Unset):
            date_expire = self.date_expire.isoformat()

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        complete = self.complete

        not_id = self.not_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if ops_id is not UNSET:
            field_dict["OpsId"] = ops_id
        if job_id is not UNSET:
            field_dict["JobId"] = job_id
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if condition is not UNSET:
            field_dict["Condition"] = condition
        if cause is not UNSET:
            field_dict["Cause"] = cause
        if correction is not UNSET:
            field_dict["Correction"] = correction
        if failed_prt_id is not UNSET:
            field_dict["FailedPrtId"] = failed_prt_id
        if clm_nbr is not UNSET:
            field_dict["ClmNbr"] = clm_nbr
        if amt_clm is not UNSET:
            field_dict["AmtClm"] = amt_clm
        if use_job_prices is not UNSET:
            field_dict["UseJobPrices"] = use_job_prices
        if request is not UNSET:
            field_dict["Request"] = request
        if status is not UNSET:
            field_dict["Status"] = status
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_id_spn is not UNSET:
            field_dict["EmpIdSpn"] = emp_id_spn
        if amt_parts is not UNSET:
            field_dict["AmtParts"] = amt_parts
        if amt_cost_parts is not UNSET:
            field_dict["AmtCostParts"] = amt_cost_parts
        if amt_labor is not UNSET:
            field_dict["AmtLabor"] = amt_labor
        if amt_cost_labor is not UNSET:
            field_dict["AmtCostLabor"] = amt_cost_labor
        if amt_sublet is not UNSET:
            field_dict["AmtSublet"] = amt_sublet
        if amt_cost_sublet is not UNSET:
            field_dict["AmtCostSublet"] = amt_cost_sublet
        if amt_misc is not UNSET:
            field_dict["AmtMisc"] = amt_misc
        if amt_cost_misc is not UNSET:
            field_dict["AmtCostMisc"] = amt_cost_misc
        if amt_tax is not UNSET:
            field_dict["AmtTax"] = amt_tax
        if amt_subtotal is not UNSET:
            field_dict["AmtSubtotal"] = amt_subtotal
        if date_expire is not UNSET:
            field_dict["DateExpire"] = date_expire
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if complete is not UNSET:
            field_dict["Complete"] = complete
        if not_id is not UNSET:
            field_dict["NotId"] = not_id
        if ts is not UNSET:
            field_dict["TS"] = ts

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

        ops_id = d.pop("OpsId", UNSET)

        def _parse_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_id = _parse_job_id(d.pop("JobId", UNSET))

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        def _parse_condition(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        condition = _parse_condition(d.pop("Condition", UNSET))

        def _parse_cause(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cause = _parse_cause(d.pop("Cause", UNSET))

        def _parse_correction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        correction = _parse_correction(d.pop("Correction", UNSET))

        def _parse_failed_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failed_prt_id = _parse_failed_prt_id(d.pop("FailedPrtId", UNSET))

        def _parse_clm_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        clm_nbr = _parse_clm_nbr(d.pop("ClmNbr", UNSET))

        amt_clm = d.pop("AmtClm", UNSET)

        use_job_prices = d.pop("UseJobPrices", UNSET)

        request = d.pop("Request", UNSET)

        status = d.pop("Status", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_emp_id_spn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_spn = _parse_emp_id_spn(d.pop("EmpIdSpn", UNSET))

        amt_parts = d.pop("AmtParts", UNSET)

        amt_cost_parts = d.pop("AmtCostParts", UNSET)

        amt_labor = d.pop("AmtLabor", UNSET)

        amt_cost_labor = d.pop("AmtCostLabor", UNSET)

        amt_sublet = d.pop("AmtSublet", UNSET)

        amt_cost_sublet = d.pop("AmtCostSublet", UNSET)

        amt_misc = d.pop("AmtMisc", UNSET)

        amt_cost_misc = d.pop("AmtCostMisc", UNSET)

        amt_tax = d.pop("AmtTax", UNSET)

        amt_subtotal = d.pop("AmtSubtotal", UNSET)

        _date_expire = d.pop("DateExpire", UNSET)
        date_expire: datetime.datetime | Unset
        if isinstance(_date_expire, Unset):
            date_expire = UNSET
        else:
            date_expire = isoparse(_date_expire)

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

        complete = d.pop("Complete", UNSET)

        not_id = d.pop("NotId", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svslsops = cls(
            sls_id=sls_id,
            ops_id=ops_id,
            job_id=job_id,
            sls_typ_id=sls_typ_id,
            condition=condition,
            cause=cause,
            correction=correction,
            failed_prt_id=failed_prt_id,
            clm_nbr=clm_nbr,
            amt_clm=amt_clm,
            use_job_prices=use_job_prices,
            request=request,
            status=status,
            emp_id=emp_id,
            emp_id_spn=emp_id_spn,
            amt_parts=amt_parts,
            amt_cost_parts=amt_cost_parts,
            amt_labor=amt_labor,
            amt_cost_labor=amt_cost_labor,
            amt_sublet=amt_sublet,
            amt_cost_sublet=amt_cost_sublet,
            amt_misc=amt_misc,
            amt_cost_misc=amt_cost_misc,
            amt_tax=amt_tax,
            amt_subtotal=amt_subtotal,
            date_expire=date_expire,
            date_create=date_create,
            date_update=date_update,
            complete=complete,
            not_id=not_id,
            ts=ts,
        )

        return svslsops

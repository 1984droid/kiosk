from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVSLS")


@_attrs_define
class SVSLS:
    id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    fleet_unt_id: None | str | Unset = UNSET
    odom_in: int | Unset = UNSET
    odom_out: int | Unset = UNSET
    hrs_engine: int | Unset = UNSET
    tag: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    cus_phone_1: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_id_writer: None | str | Unset = UNSET
    emp_id_spn: None | str | Unset = UNSET
    emp_id_rev: None | str | Unset = UNSET
    priority: int | Unset = UNSET
    wait: int | Unset = UNSET
    comeback: int | Unset = UNSET
    count_jobs: int | Unset = UNSET
    count_jobs_incomplete: int | Unset = UNSET
    count_jobs_other: int | Unset = UNSET
    count_jobs_incomplete_other: int | Unset = UNSET
    amt_subtotal: float | Unset = UNSET
    amt_parts: float | Unset = UNSET
    amt_labor: float | Unset = UNSET
    amt_sublet: float | Unset = UNSET
    amt_misc: float | Unset = UNSET
    amt_supplies: float | Unset = UNSET
    amt_diagnostic: float | Unset = UNSET
    amt_tax_1: float | Unset = UNSET
    amt_tax_2: float | Unset = UNSET
    amt_cost_subtotal: float | Unset = UNSET
    amt_cost_parts: float | Unset = UNSET
    amt_cost_labor: float | Unset = UNSET
    amt_cost_sublet: float | Unset = UNSET
    amt_cost_misc: float | Unset = UNSET
    amt_subtotal_other: float | Unset = UNSET
    amt_parts_other: float | Unset = UNSET
    amt_labor_other: float | Unset = UNSET
    amt_sublet_other: float | Unset = UNSET
    amt_misc_other: float | Unset = UNSET
    amt_cost_subtotal_other: float | Unset = UNSET
    amt_cost_parts_other: float | Unset = UNSET
    amt_cost_labor_other: float | Unset = UNSET
    amt_cost_sublet_other: float | Unset = UNSET
    amt_cost_misc_other: float | Unset = UNSET
    hrs_flat: float | Unset = UNSET
    hrs_bill: float | Unset = UNSET
    hrs_cost: float | Unset = UNSET
    hrs_actual: float | Unset = UNSET
    hrs_flat_other: float | Unset = UNSET
    hrs_bill_other: float | Unset = UNSET
    hrs_cost_other: float | Unset = UNSET
    hrs_actual_other: float | Unset = UNSET
    bill_cus_id: None | str | Unset = UNSET
    bill_cus_name: None | str | Unset = UNSET
    bill_addr_1: None | str | Unset = UNSET
    bill_addr_2: None | str | Unset = UNSET
    bill_city: None | str | Unset = UNSET
    bill_county: None | str | Unset = UNSET
    bill_state: None | str | Unset = UNSET
    bill_post: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    supplies_tax_id: None | str | Unset = UNSET
    supplies_auto: int | Unset = UNSET
    diagnostic_tax_id: None | str | Unset = UNSET
    diagnostic_auto: int | Unset = UNSET
    je_id: int | Unset = UNSET
    posted: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_schedule: datetime.datetime | Unset = UNSET
    date_promise: datetime.datetime | Unset = UNSET
    date_invoice: datetime.datetime | None | Unset = UNSET
    invoice_sls_id: None | str | Unset = UNSET
    date_due: datetime.datetime | Unset = UNSET
    date_disc: datetime.datetime | Unset = UNSET
    amt_disc: float | Unset = UNSET
    estimate: int | Unset = UNSET
    estimate_sls_id: None | str | Unset = UNSET
    date_expire: datetime.datetime | Unset = UNSET
    amt_estimate: float | Unset = UNSET
    amt_estimate_revised: float | Unset = UNSET
    date_notify_diag: datetime.datetime | Unset = UNSET
    date_notify_complete: datetime.datetime | Unset = UNSET
    date_authorize: datetime.datetime | Unset = UNSET
    date_open: datetime.datetime | Unset = UNSET
    date_vin_arrive: datetime.datetime | Unset = UNSET
    status: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        fleet_unt_id: None | str | Unset
        if isinstance(self.fleet_unt_id, Unset):
            fleet_unt_id = UNSET
        else:
            fleet_unt_id = self.fleet_unt_id

        odom_in = self.odom_in

        odom_out = self.odom_out

        hrs_engine = self.hrs_engine

        tag: None | str | Unset
        if isinstance(self.tag, Unset):
            tag = UNSET
        else:
            tag = self.tag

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

        cus_phone_1: None | str | Unset
        if isinstance(self.cus_phone_1, Unset):
            cus_phone_1 = UNSET
        else:
            cus_phone_1 = self.cus_phone_1

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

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

        emp_id_writer: None | str | Unset
        if isinstance(self.emp_id_writer, Unset):
            emp_id_writer = UNSET
        else:
            emp_id_writer = self.emp_id_writer

        emp_id_spn: None | str | Unset
        if isinstance(self.emp_id_spn, Unset):
            emp_id_spn = UNSET
        else:
            emp_id_spn = self.emp_id_spn

        emp_id_rev: None | str | Unset
        if isinstance(self.emp_id_rev, Unset):
            emp_id_rev = UNSET
        else:
            emp_id_rev = self.emp_id_rev

        priority = self.priority

        wait = self.wait

        comeback = self.comeback

        count_jobs = self.count_jobs

        count_jobs_incomplete = self.count_jobs_incomplete

        count_jobs_other = self.count_jobs_other

        count_jobs_incomplete_other = self.count_jobs_incomplete_other

        amt_subtotal = self.amt_subtotal

        amt_parts = self.amt_parts

        amt_labor = self.amt_labor

        amt_sublet = self.amt_sublet

        amt_misc = self.amt_misc

        amt_supplies = self.amt_supplies

        amt_diagnostic = self.amt_diagnostic

        amt_tax_1 = self.amt_tax_1

        amt_tax_2 = self.amt_tax_2

        amt_cost_subtotal = self.amt_cost_subtotal

        amt_cost_parts = self.amt_cost_parts

        amt_cost_labor = self.amt_cost_labor

        amt_cost_sublet = self.amt_cost_sublet

        amt_cost_misc = self.amt_cost_misc

        amt_subtotal_other = self.amt_subtotal_other

        amt_parts_other = self.amt_parts_other

        amt_labor_other = self.amt_labor_other

        amt_sublet_other = self.amt_sublet_other

        amt_misc_other = self.amt_misc_other

        amt_cost_subtotal_other = self.amt_cost_subtotal_other

        amt_cost_parts_other = self.amt_cost_parts_other

        amt_cost_labor_other = self.amt_cost_labor_other

        amt_cost_sublet_other = self.amt_cost_sublet_other

        amt_cost_misc_other = self.amt_cost_misc_other

        hrs_flat = self.hrs_flat

        hrs_bill = self.hrs_bill

        hrs_cost = self.hrs_cost

        hrs_actual = self.hrs_actual

        hrs_flat_other = self.hrs_flat_other

        hrs_bill_other = self.hrs_bill_other

        hrs_cost_other = self.hrs_cost_other

        hrs_actual_other = self.hrs_actual_other

        bill_cus_id: None | str | Unset
        if isinstance(self.bill_cus_id, Unset):
            bill_cus_id = UNSET
        else:
            bill_cus_id = self.bill_cus_id

        bill_cus_name: None | str | Unset
        if isinstance(self.bill_cus_name, Unset):
            bill_cus_name = UNSET
        else:
            bill_cus_name = self.bill_cus_name

        bill_addr_1: None | str | Unset
        if isinstance(self.bill_addr_1, Unset):
            bill_addr_1 = UNSET
        else:
            bill_addr_1 = self.bill_addr_1

        bill_addr_2: None | str | Unset
        if isinstance(self.bill_addr_2, Unset):
            bill_addr_2 = UNSET
        else:
            bill_addr_2 = self.bill_addr_2

        bill_city: None | str | Unset
        if isinstance(self.bill_city, Unset):
            bill_city = UNSET
        else:
            bill_city = self.bill_city

        bill_county: None | str | Unset
        if isinstance(self.bill_county, Unset):
            bill_county = UNSET
        else:
            bill_county = self.bill_county

        bill_state: None | str | Unset
        if isinstance(self.bill_state, Unset):
            bill_state = UNSET
        else:
            bill_state = self.bill_state

        bill_post: None | str | Unset
        if isinstance(self.bill_post, Unset):
            bill_post = UNSET
        else:
            bill_post = self.bill_post

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        supplies_tax_id: None | str | Unset
        if isinstance(self.supplies_tax_id, Unset):
            supplies_tax_id = UNSET
        else:
            supplies_tax_id = self.supplies_tax_id

        supplies_auto = self.supplies_auto

        diagnostic_tax_id: None | str | Unset
        if isinstance(self.diagnostic_tax_id, Unset):
            diagnostic_tax_id = UNSET
        else:
            diagnostic_tax_id = self.diagnostic_tax_id

        diagnostic_auto = self.diagnostic_auto

        je_id = self.je_id

        posted = self.posted

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        date_schedule: str | Unset = UNSET
        if not isinstance(self.date_schedule, Unset):
            date_schedule = self.date_schedule.isoformat()

        date_promise: str | Unset = UNSET
        if not isinstance(self.date_promise, Unset):
            date_promise = self.date_promise.isoformat()

        date_invoice: None | str | Unset
        if isinstance(self.date_invoice, Unset):
            date_invoice = UNSET
        elif isinstance(self.date_invoice, datetime.datetime):
            date_invoice = self.date_invoice.isoformat()
        else:
            date_invoice = self.date_invoice

        invoice_sls_id: None | str | Unset
        if isinstance(self.invoice_sls_id, Unset):
            invoice_sls_id = UNSET
        else:
            invoice_sls_id = self.invoice_sls_id

        date_due: str | Unset = UNSET
        if not isinstance(self.date_due, Unset):
            date_due = self.date_due.isoformat()

        date_disc: str | Unset = UNSET
        if not isinstance(self.date_disc, Unset):
            date_disc = self.date_disc.isoformat()

        amt_disc = self.amt_disc

        estimate = self.estimate

        estimate_sls_id: None | str | Unset
        if isinstance(self.estimate_sls_id, Unset):
            estimate_sls_id = UNSET
        else:
            estimate_sls_id = self.estimate_sls_id

        date_expire: str | Unset = UNSET
        if not isinstance(self.date_expire, Unset):
            date_expire = self.date_expire.isoformat()

        amt_estimate = self.amt_estimate

        amt_estimate_revised = self.amt_estimate_revised

        date_notify_diag: str | Unset = UNSET
        if not isinstance(self.date_notify_diag, Unset):
            date_notify_diag = self.date_notify_diag.isoformat()

        date_notify_complete: str | Unset = UNSET
        if not isinstance(self.date_notify_complete, Unset):
            date_notify_complete = self.date_notify_complete.isoformat()

        date_authorize: str | Unset = UNSET
        if not isinstance(self.date_authorize, Unset):
            date_authorize = self.date_authorize.isoformat()

        date_open: str | Unset = UNSET
        if not isinstance(self.date_open, Unset):
            date_open = self.date_open.isoformat()

        date_vin_arrive: str | Unset = UNSET
        if not isinstance(self.date_vin_arrive, Unset):
            date_vin_arrive = self.date_vin_arrive.isoformat()

        status = self.status

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if fleet_unt_id is not UNSET:
            field_dict["FleetUntId"] = fleet_unt_id
        if odom_in is not UNSET:
            field_dict["OdomIn"] = odom_in
        if odom_out is not UNSET:
            field_dict["OdomOut"] = odom_out
        if hrs_engine is not UNSET:
            field_dict["HrsEngine"] = hrs_engine
        if tag is not UNSET:
            field_dict["Tag"] = tag
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if cus_phone_1 is not UNSET:
            field_dict["CusPhone1"] = cus_phone_1
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if email is not UNSET:
            field_dict["Email"] = email
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_id_writer is not UNSET:
            field_dict["EmpIdWriter"] = emp_id_writer
        if emp_id_spn is not UNSET:
            field_dict["EmpIdSpn"] = emp_id_spn
        if emp_id_rev is not UNSET:
            field_dict["EmpIdRev"] = emp_id_rev
        if priority is not UNSET:
            field_dict["Priority"] = priority
        if wait is not UNSET:
            field_dict["Wait"] = wait
        if comeback is not UNSET:
            field_dict["Comeback"] = comeback
        if count_jobs is not UNSET:
            field_dict["CountJobs"] = count_jobs
        if count_jobs_incomplete is not UNSET:
            field_dict["CountJobsIncomplete"] = count_jobs_incomplete
        if count_jobs_other is not UNSET:
            field_dict["CountJobsOther"] = count_jobs_other
        if count_jobs_incomplete_other is not UNSET:
            field_dict["CountJobsIncompleteOther"] = count_jobs_incomplete_other
        if amt_subtotal is not UNSET:
            field_dict["AmtSubtotal"] = amt_subtotal
        if amt_parts is not UNSET:
            field_dict["AmtParts"] = amt_parts
        if amt_labor is not UNSET:
            field_dict["AmtLabor"] = amt_labor
        if amt_sublet is not UNSET:
            field_dict["AmtSublet"] = amt_sublet
        if amt_misc is not UNSET:
            field_dict["AmtMisc"] = amt_misc
        if amt_supplies is not UNSET:
            field_dict["AmtSupplies"] = amt_supplies
        if amt_diagnostic is not UNSET:
            field_dict["AmtDiagnostic"] = amt_diagnostic
        if amt_tax_1 is not UNSET:
            field_dict["AmtTax1"] = amt_tax_1
        if amt_tax_2 is not UNSET:
            field_dict["AmtTax2"] = amt_tax_2
        if amt_cost_subtotal is not UNSET:
            field_dict["AmtCostSubtotal"] = amt_cost_subtotal
        if amt_cost_parts is not UNSET:
            field_dict["AmtCostParts"] = amt_cost_parts
        if amt_cost_labor is not UNSET:
            field_dict["AmtCostLabor"] = amt_cost_labor
        if amt_cost_sublet is not UNSET:
            field_dict["AmtCostSublet"] = amt_cost_sublet
        if amt_cost_misc is not UNSET:
            field_dict["AmtCostMisc"] = amt_cost_misc
        if amt_subtotal_other is not UNSET:
            field_dict["AmtSubtotalOther"] = amt_subtotal_other
        if amt_parts_other is not UNSET:
            field_dict["AmtPartsOther"] = amt_parts_other
        if amt_labor_other is not UNSET:
            field_dict["AmtLaborOther"] = amt_labor_other
        if amt_sublet_other is not UNSET:
            field_dict["AmtSubletOther"] = amt_sublet_other
        if amt_misc_other is not UNSET:
            field_dict["AmtMiscOther"] = amt_misc_other
        if amt_cost_subtotal_other is not UNSET:
            field_dict["AmtCostSubtotalOther"] = amt_cost_subtotal_other
        if amt_cost_parts_other is not UNSET:
            field_dict["AmtCostPartsOther"] = amt_cost_parts_other
        if amt_cost_labor_other is not UNSET:
            field_dict["AmtCostLaborOther"] = amt_cost_labor_other
        if amt_cost_sublet_other is not UNSET:
            field_dict["AmtCostSubletOther"] = amt_cost_sublet_other
        if amt_cost_misc_other is not UNSET:
            field_dict["AmtCostMiscOther"] = amt_cost_misc_other
        if hrs_flat is not UNSET:
            field_dict["HrsFlat"] = hrs_flat
        if hrs_bill is not UNSET:
            field_dict["HrsBill"] = hrs_bill
        if hrs_cost is not UNSET:
            field_dict["HrsCost"] = hrs_cost
        if hrs_actual is not UNSET:
            field_dict["HrsActual"] = hrs_actual
        if hrs_flat_other is not UNSET:
            field_dict["HrsFlatOther"] = hrs_flat_other
        if hrs_bill_other is not UNSET:
            field_dict["HrsBillOther"] = hrs_bill_other
        if hrs_cost_other is not UNSET:
            field_dict["HrsCostOther"] = hrs_cost_other
        if hrs_actual_other is not UNSET:
            field_dict["HrsActualOther"] = hrs_actual_other
        if bill_cus_id is not UNSET:
            field_dict["BillCusId"] = bill_cus_id
        if bill_cus_name is not UNSET:
            field_dict["BillCusName"] = bill_cus_name
        if bill_addr_1 is not UNSET:
            field_dict["BillAddr1"] = bill_addr_1
        if bill_addr_2 is not UNSET:
            field_dict["BillAddr2"] = bill_addr_2
        if bill_city is not UNSET:
            field_dict["BillCity"] = bill_city
        if bill_county is not UNSET:
            field_dict["BillCounty"] = bill_county
        if bill_state is not UNSET:
            field_dict["BillState"] = bill_state
        if bill_post is not UNSET:
            field_dict["BillPost"] = bill_post
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if supplies_tax_id is not UNSET:
            field_dict["SuppliesTaxId"] = supplies_tax_id
        if supplies_auto is not UNSET:
            field_dict["SuppliesAuto"] = supplies_auto
        if diagnostic_tax_id is not UNSET:
            field_dict["DiagnosticTaxId"] = diagnostic_tax_id
        if diagnostic_auto is not UNSET:
            field_dict["DiagnosticAuto"] = diagnostic_auto
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_schedule is not UNSET:
            field_dict["DateSchedule"] = date_schedule
        if date_promise is not UNSET:
            field_dict["DatePromise"] = date_promise
        if date_invoice is not UNSET:
            field_dict["DateInvoice"] = date_invoice
        if invoice_sls_id is not UNSET:
            field_dict["InvoiceSlsId"] = invoice_sls_id
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if date_disc is not UNSET:
            field_dict["DateDisc"] = date_disc
        if amt_disc is not UNSET:
            field_dict["AmtDisc"] = amt_disc
        if estimate is not UNSET:
            field_dict["Estimate"] = estimate
        if estimate_sls_id is not UNSET:
            field_dict["EstimateSlsId"] = estimate_sls_id
        if date_expire is not UNSET:
            field_dict["DateExpire"] = date_expire
        if amt_estimate is not UNSET:
            field_dict["AmtEstimate"] = amt_estimate
        if amt_estimate_revised is not UNSET:
            field_dict["AmtEstimateRevised"] = amt_estimate_revised
        if date_notify_diag is not UNSET:
            field_dict["DateNotifyDiag"] = date_notify_diag
        if date_notify_complete is not UNSET:
            field_dict["DateNotifyComplete"] = date_notify_complete
        if date_authorize is not UNSET:
            field_dict["DateAuthorize"] = date_authorize
        if date_open is not UNSET:
            field_dict["DateOpen"] = date_open
        if date_vin_arrive is not UNSET:
            field_dict["DateVinArrive"] = date_vin_arrive
        if status is not UNSET:
            field_dict["Status"] = status
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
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

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

        def _parse_fleet_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet_unt_id = _parse_fleet_unt_id(d.pop("FleetUntId", UNSET))

        odom_in = d.pop("OdomIn", UNSET)

        odom_out = d.pop("OdomOut", UNSET)

        hrs_engine = d.pop("HrsEngine", UNSET)

        def _parse_tag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag = _parse_tag(d.pop("Tag", UNSET))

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

        def _parse_cus_phone_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_phone_1 = _parse_cus_phone_1(d.pop("CusPhone1", UNSET))

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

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

        def _parse_emp_id_writer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_writer = _parse_emp_id_writer(d.pop("EmpIdWriter", UNSET))

        def _parse_emp_id_spn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_spn = _parse_emp_id_spn(d.pop("EmpIdSpn", UNSET))

        def _parse_emp_id_rev(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_rev = _parse_emp_id_rev(d.pop("EmpIdRev", UNSET))

        priority = d.pop("Priority", UNSET)

        wait = d.pop("Wait", UNSET)

        comeback = d.pop("Comeback", UNSET)

        count_jobs = d.pop("CountJobs", UNSET)

        count_jobs_incomplete = d.pop("CountJobsIncomplete", UNSET)

        count_jobs_other = d.pop("CountJobsOther", UNSET)

        count_jobs_incomplete_other = d.pop("CountJobsIncompleteOther", UNSET)

        amt_subtotal = d.pop("AmtSubtotal", UNSET)

        amt_parts = d.pop("AmtParts", UNSET)

        amt_labor = d.pop("AmtLabor", UNSET)

        amt_sublet = d.pop("AmtSublet", UNSET)

        amt_misc = d.pop("AmtMisc", UNSET)

        amt_supplies = d.pop("AmtSupplies", UNSET)

        amt_diagnostic = d.pop("AmtDiagnostic", UNSET)

        amt_tax_1 = d.pop("AmtTax1", UNSET)

        amt_tax_2 = d.pop("AmtTax2", UNSET)

        amt_cost_subtotal = d.pop("AmtCostSubtotal", UNSET)

        amt_cost_parts = d.pop("AmtCostParts", UNSET)

        amt_cost_labor = d.pop("AmtCostLabor", UNSET)

        amt_cost_sublet = d.pop("AmtCostSublet", UNSET)

        amt_cost_misc = d.pop("AmtCostMisc", UNSET)

        amt_subtotal_other = d.pop("AmtSubtotalOther", UNSET)

        amt_parts_other = d.pop("AmtPartsOther", UNSET)

        amt_labor_other = d.pop("AmtLaborOther", UNSET)

        amt_sublet_other = d.pop("AmtSubletOther", UNSET)

        amt_misc_other = d.pop("AmtMiscOther", UNSET)

        amt_cost_subtotal_other = d.pop("AmtCostSubtotalOther", UNSET)

        amt_cost_parts_other = d.pop("AmtCostPartsOther", UNSET)

        amt_cost_labor_other = d.pop("AmtCostLaborOther", UNSET)

        amt_cost_sublet_other = d.pop("AmtCostSubletOther", UNSET)

        amt_cost_misc_other = d.pop("AmtCostMiscOther", UNSET)

        hrs_flat = d.pop("HrsFlat", UNSET)

        hrs_bill = d.pop("HrsBill", UNSET)

        hrs_cost = d.pop("HrsCost", UNSET)

        hrs_actual = d.pop("HrsActual", UNSET)

        hrs_flat_other = d.pop("HrsFlatOther", UNSET)

        hrs_bill_other = d.pop("HrsBillOther", UNSET)

        hrs_cost_other = d.pop("HrsCostOther", UNSET)

        hrs_actual_other = d.pop("HrsActualOther", UNSET)

        def _parse_bill_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_cus_id = _parse_bill_cus_id(d.pop("BillCusId", UNSET))

        def _parse_bill_cus_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_cus_name = _parse_bill_cus_name(d.pop("BillCusName", UNSET))

        def _parse_bill_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_addr_1 = _parse_bill_addr_1(d.pop("BillAddr1", UNSET))

        def _parse_bill_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_addr_2 = _parse_bill_addr_2(d.pop("BillAddr2", UNSET))

        def _parse_bill_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_city = _parse_bill_city(d.pop("BillCity", UNSET))

        def _parse_bill_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_county = _parse_bill_county(d.pop("BillCounty", UNSET))

        def _parse_bill_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_state = _parse_bill_state(d.pop("BillState", UNSET))

        def _parse_bill_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_post = _parse_bill_post(d.pop("BillPost", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        def _parse_supplies_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplies_tax_id = _parse_supplies_tax_id(d.pop("SuppliesTaxId", UNSET))

        supplies_auto = d.pop("SuppliesAuto", UNSET)

        def _parse_diagnostic_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        diagnostic_tax_id = _parse_diagnostic_tax_id(d.pop("DiagnosticTaxId", UNSET))

        diagnostic_auto = d.pop("DiagnosticAuto", UNSET)

        je_id = d.pop("JeId", UNSET)

        posted = d.pop("Posted", UNSET)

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

        _date_schedule = d.pop("DateSchedule", UNSET)
        date_schedule: datetime.datetime | Unset
        if isinstance(_date_schedule, Unset):
            date_schedule = UNSET
        else:
            date_schedule = isoparse(_date_schedule)

        _date_promise = d.pop("DatePromise", UNSET)
        date_promise: datetime.datetime | Unset
        if isinstance(_date_promise, Unset):
            date_promise = UNSET
        else:
            date_promise = isoparse(_date_promise)

        def _parse_date_invoice(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_invoice_type_0 = isoparse(data)

                return date_invoice_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_invoice = _parse_date_invoice(d.pop("DateInvoice", UNSET))

        def _parse_invoice_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_sls_id = _parse_invoice_sls_id(d.pop("InvoiceSlsId", UNSET))

        _date_due = d.pop("DateDue", UNSET)
        date_due: datetime.datetime | Unset
        if isinstance(_date_due, Unset):
            date_due = UNSET
        else:
            date_due = isoparse(_date_due)

        _date_disc = d.pop("DateDisc", UNSET)
        date_disc: datetime.datetime | Unset
        if isinstance(_date_disc, Unset):
            date_disc = UNSET
        else:
            date_disc = isoparse(_date_disc)

        amt_disc = d.pop("AmtDisc", UNSET)

        estimate = d.pop("Estimate", UNSET)

        def _parse_estimate_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimate_sls_id = _parse_estimate_sls_id(d.pop("EstimateSlsId", UNSET))

        _date_expire = d.pop("DateExpire", UNSET)
        date_expire: datetime.datetime | Unset
        if isinstance(_date_expire, Unset):
            date_expire = UNSET
        else:
            date_expire = isoparse(_date_expire)

        amt_estimate = d.pop("AmtEstimate", UNSET)

        amt_estimate_revised = d.pop("AmtEstimateRevised", UNSET)

        _date_notify_diag = d.pop("DateNotifyDiag", UNSET)
        date_notify_diag: datetime.datetime | Unset
        if isinstance(_date_notify_diag, Unset):
            date_notify_diag = UNSET
        else:
            date_notify_diag = isoparse(_date_notify_diag)

        _date_notify_complete = d.pop("DateNotifyComplete", UNSET)
        date_notify_complete: datetime.datetime | Unset
        if isinstance(_date_notify_complete, Unset):
            date_notify_complete = UNSET
        else:
            date_notify_complete = isoparse(_date_notify_complete)

        _date_authorize = d.pop("DateAuthorize", UNSET)
        date_authorize: datetime.datetime | Unset
        if isinstance(_date_authorize, Unset):
            date_authorize = UNSET
        else:
            date_authorize = isoparse(_date_authorize)

        _date_open = d.pop("DateOpen", UNSET)
        date_open: datetime.datetime | Unset
        if isinstance(_date_open, Unset):
            date_open = UNSET
        else:
            date_open = isoparse(_date_open)

        _date_vin_arrive = d.pop("DateVinArrive", UNSET)
        date_vin_arrive: datetime.datetime | Unset
        if isinstance(_date_vin_arrive, Unset):
            date_vin_arrive = UNSET
        else:
            date_vin_arrive = isoparse(_date_vin_arrive)

        status = d.pop("Status", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svsls = cls(
            id=id,
            sls_typ_id=sls_typ_id,
            unt_id=unt_id,
            vin=vin,
            fleet_unt_id=fleet_unt_id,
            odom_in=odom_in,
            odom_out=odom_out,
            hrs_engine=hrs_engine,
            tag=tag,
            cus_id=cus_id,
            cus_name=cus_name,
            cus_phone_1=cus_phone_1,
            ref=ref,
            email=email,
            emp_id=emp_id,
            emp_id_writer=emp_id_writer,
            emp_id_spn=emp_id_spn,
            emp_id_rev=emp_id_rev,
            priority=priority,
            wait=wait,
            comeback=comeback,
            count_jobs=count_jobs,
            count_jobs_incomplete=count_jobs_incomplete,
            count_jobs_other=count_jobs_other,
            count_jobs_incomplete_other=count_jobs_incomplete_other,
            amt_subtotal=amt_subtotal,
            amt_parts=amt_parts,
            amt_labor=amt_labor,
            amt_sublet=amt_sublet,
            amt_misc=amt_misc,
            amt_supplies=amt_supplies,
            amt_diagnostic=amt_diagnostic,
            amt_tax_1=amt_tax_1,
            amt_tax_2=amt_tax_2,
            amt_cost_subtotal=amt_cost_subtotal,
            amt_cost_parts=amt_cost_parts,
            amt_cost_labor=amt_cost_labor,
            amt_cost_sublet=amt_cost_sublet,
            amt_cost_misc=amt_cost_misc,
            amt_subtotal_other=amt_subtotal_other,
            amt_parts_other=amt_parts_other,
            amt_labor_other=amt_labor_other,
            amt_sublet_other=amt_sublet_other,
            amt_misc_other=amt_misc_other,
            amt_cost_subtotal_other=amt_cost_subtotal_other,
            amt_cost_parts_other=amt_cost_parts_other,
            amt_cost_labor_other=amt_cost_labor_other,
            amt_cost_sublet_other=amt_cost_sublet_other,
            amt_cost_misc_other=amt_cost_misc_other,
            hrs_flat=hrs_flat,
            hrs_bill=hrs_bill,
            hrs_cost=hrs_cost,
            hrs_actual=hrs_actual,
            hrs_flat_other=hrs_flat_other,
            hrs_bill_other=hrs_bill_other,
            hrs_cost_other=hrs_cost_other,
            hrs_actual_other=hrs_actual_other,
            bill_cus_id=bill_cus_id,
            bill_cus_name=bill_cus_name,
            bill_addr_1=bill_addr_1,
            bill_addr_2=bill_addr_2,
            bill_city=bill_city,
            bill_county=bill_county,
            bill_state=bill_state,
            bill_post=bill_post,
            trm_id=trm_id,
            tax_id=tax_id,
            supplies_tax_id=supplies_tax_id,
            supplies_auto=supplies_auto,
            diagnostic_tax_id=diagnostic_tax_id,
            diagnostic_auto=diagnostic_auto,
            je_id=je_id,
            posted=posted,
            date_create=date_create,
            date_update=date_update,
            date_schedule=date_schedule,
            date_promise=date_promise,
            date_invoice=date_invoice,
            invoice_sls_id=invoice_sls_id,
            date_due=date_due,
            date_disc=date_disc,
            amt_disc=amt_disc,
            estimate=estimate,
            estimate_sls_id=estimate_sls_id,
            date_expire=date_expire,
            amt_estimate=amt_estimate,
            amt_estimate_revised=amt_estimate_revised,
            date_notify_diag=date_notify_diag,
            date_notify_complete=date_notify_complete,
            date_authorize=date_authorize,
            date_open=date_open,
            date_vin_arrive=date_vin_arrive,
            status=status,
            brn_id=brn_id,
            ts=ts,
        )

        return svsls

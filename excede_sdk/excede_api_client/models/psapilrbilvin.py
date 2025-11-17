from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPILRBILVIN")


@_attrs_define
class PSAPILRBILVIN:
    con_ids: None | str | Unset = UNSET
    unt_ids: None | str | Unset = UNSET
    vins: None | str | Unset = UNSET
    fleet_unt_ids: None | str | Unset = UNSET
    bil_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    cus_addr_1: None | str | Unset = UNSET
    cus_addr_2: None | str | Unset = UNSET
    cus_city: None | str | Unset = UNSET
    cus_county: None | str | Unset = UNSET
    cus_state: None | str | Unset = UNSET
    cus_post: None | str | Unset = UNSET
    cus_phone: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    drv_trip_rpt_complete: int | Unset = UNSET
    drv_fuel_rec_received: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    amt_cost: float | Unset = UNSET
    amt_subtotal: float | Unset = UNSET
    amt_tax_1: float | Unset = UNSET
    amt_tax_2: float | Unset = UNSET
    je_id: int | Unset = UNSET
    posted: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_invoice: datetime.datetime | None | Unset = UNSET
    invoice_bil_id: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    date_due: datetime.datetime | Unset = UNSET
    date_disc: datetime.datetime | Unset = UNSET
    amt_disc: float | Unset = UNSET
    status: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        con_ids: None | str | Unset
        if isinstance(self.con_ids, Unset):
            con_ids = UNSET
        else:
            con_ids = self.con_ids

        unt_ids: None | str | Unset
        if isinstance(self.unt_ids, Unset):
            unt_ids = UNSET
        else:
            unt_ids = self.unt_ids

        vins: None | str | Unset
        if isinstance(self.vins, Unset):
            vins = UNSET
        else:
            vins = self.vins

        fleet_unt_ids: None | str | Unset
        if isinstance(self.fleet_unt_ids, Unset):
            fleet_unt_ids = UNSET
        else:
            fleet_unt_ids = self.fleet_unt_ids

        bil_id: None | str | Unset
        if isinstance(self.bil_id, Unset):
            bil_id = UNSET
        else:
            bil_id = self.bil_id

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

        cus_addr_1: None | str | Unset
        if isinstance(self.cus_addr_1, Unset):
            cus_addr_1 = UNSET
        else:
            cus_addr_1 = self.cus_addr_1

        cus_addr_2: None | str | Unset
        if isinstance(self.cus_addr_2, Unset):
            cus_addr_2 = UNSET
        else:
            cus_addr_2 = self.cus_addr_2

        cus_city: None | str | Unset
        if isinstance(self.cus_city, Unset):
            cus_city = UNSET
        else:
            cus_city = self.cus_city

        cus_county: None | str | Unset
        if isinstance(self.cus_county, Unset):
            cus_county = UNSET
        else:
            cus_county = self.cus_county

        cus_state: None | str | Unset
        if isinstance(self.cus_state, Unset):
            cus_state = UNSET
        else:
            cus_state = self.cus_state

        cus_post: None | str | Unset
        if isinstance(self.cus_post, Unset):
            cus_post = UNSET
        else:
            cus_post = self.cus_post

        cus_phone: None | str | Unset
        if isinstance(self.cus_phone, Unset):
            cus_phone = UNSET
        else:
            cus_phone = self.cus_phone

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

        drv_trip_rpt_complete = self.drv_trip_rpt_complete

        drv_fuel_rec_received = self.drv_fuel_rec_received

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        count_items = self.count_items

        amt_cost = self.amt_cost

        amt_subtotal = self.amt_subtotal

        amt_tax_1 = self.amt_tax_1

        amt_tax_2 = self.amt_tax_2

        je_id = self.je_id

        posted = self.posted

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        date_invoice: None | str | Unset
        if isinstance(self.date_invoice, Unset):
            date_invoice = UNSET
        elif isinstance(self.date_invoice, datetime.datetime):
            date_invoice = self.date_invoice.isoformat()
        else:
            date_invoice = self.date_invoice

        invoice_bil_id: None | str | Unset
        if isinstance(self.invoice_bil_id, Unset):
            invoice_bil_id = UNSET
        else:
            invoice_bil_id = self.invoice_bil_id

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        date_due: str | Unset = UNSET
        if not isinstance(self.date_due, Unset):
            date_due = self.date_due.isoformat()

        date_disc: str | Unset = UNSET
        if not isinstance(self.date_disc, Unset):
            date_disc = self.date_disc.isoformat()

        amt_disc = self.amt_disc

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
        if con_ids is not UNSET:
            field_dict["ConIds"] = con_ids
        if unt_ids is not UNSET:
            field_dict["UntIds"] = unt_ids
        if vins is not UNSET:
            field_dict["Vins"] = vins
        if fleet_unt_ids is not UNSET:
            field_dict["FleetUntIds"] = fleet_unt_ids
        if bil_id is not UNSET:
            field_dict["BilId"] = bil_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if cus_addr_1 is not UNSET:
            field_dict["CusAddr1"] = cus_addr_1
        if cus_addr_2 is not UNSET:
            field_dict["CusAddr2"] = cus_addr_2
        if cus_city is not UNSET:
            field_dict["CusCity"] = cus_city
        if cus_county is not UNSET:
            field_dict["CusCounty"] = cus_county
        if cus_state is not UNSET:
            field_dict["CusState"] = cus_state
        if cus_post is not UNSET:
            field_dict["CusPost"] = cus_post
        if cus_phone is not UNSET:
            field_dict["CusPhone"] = cus_phone
        if email is not UNSET:
            field_dict["Email"] = email
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if drv_trip_rpt_complete is not UNSET:
            field_dict["DrvTripRptComplete"] = drv_trip_rpt_complete
        if drv_fuel_rec_received is not UNSET:
            field_dict["DrvFuelRecReceived"] = drv_fuel_rec_received
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if amt_subtotal is not UNSET:
            field_dict["AmtSubtotal"] = amt_subtotal
        if amt_tax_1 is not UNSET:
            field_dict["AmtTax1"] = amt_tax_1
        if amt_tax_2 is not UNSET:
            field_dict["AmtTax2"] = amt_tax_2
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_invoice is not UNSET:
            field_dict["DateInvoice"] = date_invoice
        if invoice_bil_id is not UNSET:
            field_dict["InvoiceBilId"] = invoice_bil_id
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if date_disc is not UNSET:
            field_dict["DateDisc"] = date_disc
        if amt_disc is not UNSET:
            field_dict["AmtDisc"] = amt_disc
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

        def _parse_con_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_ids = _parse_con_ids(d.pop("ConIds", UNSET))

        def _parse_unt_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_ids = _parse_unt_ids(d.pop("UntIds", UNSET))

        def _parse_vins(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vins = _parse_vins(d.pop("Vins", UNSET))

        def _parse_fleet_unt_ids(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet_unt_ids = _parse_fleet_unt_ids(d.pop("FleetUntIds", UNSET))

        def _parse_bil_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bil_id = _parse_bil_id(d.pop("BilId", UNSET))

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

        def _parse_cus_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_addr_1 = _parse_cus_addr_1(d.pop("CusAddr1", UNSET))

        def _parse_cus_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_addr_2 = _parse_cus_addr_2(d.pop("CusAddr2", UNSET))

        def _parse_cus_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_city = _parse_cus_city(d.pop("CusCity", UNSET))

        def _parse_cus_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_county = _parse_cus_county(d.pop("CusCounty", UNSET))

        def _parse_cus_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_state = _parse_cus_state(d.pop("CusState", UNSET))

        def _parse_cus_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_post = _parse_cus_post(d.pop("CusPost", UNSET))

        def _parse_cus_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_phone = _parse_cus_phone(d.pop("CusPhone", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("Email", UNSET))

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

        drv_trip_rpt_complete = d.pop("DrvTripRptComplete", UNSET)

        drv_fuel_rec_received = d.pop("DrvFuelRecReceived", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        count_items = d.pop("CountItems", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        amt_subtotal = d.pop("AmtSubtotal", UNSET)

        amt_tax_1 = d.pop("AmtTax1", UNSET)

        amt_tax_2 = d.pop("AmtTax2", UNSET)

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

        def _parse_invoice_bil_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_bil_id = _parse_invoice_bil_id(d.pop("InvoiceBilId", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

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

        psapilrbilvin = cls(
            con_ids=con_ids,
            unt_ids=unt_ids,
            vins=vins,
            fleet_unt_ids=fleet_unt_ids,
            bil_id=bil_id,
            cus_id=cus_id,
            cus_name=cus_name,
            cus_addr_1=cus_addr_1,
            cus_addr_2=cus_addr_2,
            cus_city=cus_city,
            cus_county=cus_county,
            cus_state=cus_state,
            cus_post=cus_post,
            cus_phone=cus_phone,
            email=email,
            ref=ref,
            drv_trip_rpt_complete=drv_trip_rpt_complete,
            drv_fuel_rec_received=drv_fuel_rec_received,
            emp_id=emp_id,
            count_items=count_items,
            amt_cost=amt_cost,
            amt_subtotal=amt_subtotal,
            amt_tax_1=amt_tax_1,
            amt_tax_2=amt_tax_2,
            je_id=je_id,
            posted=posted,
            date_create=date_create,
            date_update=date_update,
            date_invoice=date_invoice,
            invoice_bil_id=invoice_bil_id,
            trm_id=trm_id,
            date_due=date_due,
            date_disc=date_disc,
            amt_disc=amt_disc,
            status=status,
            brn_id=brn_id,
            ts=ts,
        )

        return psapilrbilvin

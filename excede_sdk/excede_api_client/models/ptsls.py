from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTSLS")


@_attrs_define
class PTSLS:
    id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    ship_addr_1: None | str | Unset = UNSET
    ship_addr_2: None | str | Unset = UNSET
    ship_city: None | str | Unset = UNSET
    ship_county: None | str | Unset = UNSET
    ship_state: None | str | Unset = UNSET
    ship_post: None | str | Unset = UNSET
    ship_phone_1: None | str | Unset = UNSET
    cus_pur_nbr: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_id_spn: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    amt_cost: float | Unset = UNSET
    amt_subtotal: float | Unset = UNSET
    amt_tax_1: float | Unset = UNSET
    amt_tax_2: float | Unset = UNSET
    bill_cus_id: None | str | Unset = UNSET
    bill_cus_name: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    shp_id: None | str | Unset = UNSET
    fob: None | str | Unset = UNSET
    waybill_num: None | str | Unset = UNSET
    date_ship: datetime.datetime | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    je_id: int | Unset = UNSET
    posted: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_invoice: datetime.datetime | None | Unset = UNSET
    invoice_sls_id: None | str | Unset = UNSET
    date_due: datetime.datetime | Unset = UNSET
    date_disc: datetime.datetime | Unset = UNSET
    amt_disc: float | Unset = UNSET
    estimate: int | Unset = UNSET
    estimate_sls_id: None | str | Unset = UNSET
    date_expire: datetime.datetime | Unset = UNSET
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

        ship_addr_1: None | str | Unset
        if isinstance(self.ship_addr_1, Unset):
            ship_addr_1 = UNSET
        else:
            ship_addr_1 = self.ship_addr_1

        ship_addr_2: None | str | Unset
        if isinstance(self.ship_addr_2, Unset):
            ship_addr_2 = UNSET
        else:
            ship_addr_2 = self.ship_addr_2

        ship_city: None | str | Unset
        if isinstance(self.ship_city, Unset):
            ship_city = UNSET
        else:
            ship_city = self.ship_city

        ship_county: None | str | Unset
        if isinstance(self.ship_county, Unset):
            ship_county = UNSET
        else:
            ship_county = self.ship_county

        ship_state: None | str | Unset
        if isinstance(self.ship_state, Unset):
            ship_state = UNSET
        else:
            ship_state = self.ship_state

        ship_post: None | str | Unset
        if isinstance(self.ship_post, Unset):
            ship_post = UNSET
        else:
            ship_post = self.ship_post

        ship_phone_1: None | str | Unset
        if isinstance(self.ship_phone_1, Unset):
            ship_phone_1 = UNSET
        else:
            ship_phone_1 = self.ship_phone_1

        cus_pur_nbr: None | str | Unset
        if isinstance(self.cus_pur_nbr, Unset):
            cus_pur_nbr = UNSET
        else:
            cus_pur_nbr = self.cus_pur_nbr

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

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

        count_items = self.count_items

        amt_cost = self.amt_cost

        amt_subtotal = self.amt_subtotal

        amt_tax_1 = self.amt_tax_1

        amt_tax_2 = self.amt_tax_2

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

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        shp_id: None | str | Unset
        if isinstance(self.shp_id, Unset):
            shp_id = UNSET
        else:
            shp_id = self.shp_id

        fob: None | str | Unset
        if isinstance(self.fob, Unset):
            fob = UNSET
        else:
            fob = self.fob

        waybill_num: None | str | Unset
        if isinstance(self.waybill_num, Unset):
            waybill_num = UNSET
        else:
            waybill_num = self.waybill_num

        date_ship: str | Unset = UNSET
        if not isinstance(self.date_ship, Unset):
            date_ship = self.date_ship.isoformat()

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
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if ship_addr_1 is not UNSET:
            field_dict["ShipAddr1"] = ship_addr_1
        if ship_addr_2 is not UNSET:
            field_dict["ShipAddr2"] = ship_addr_2
        if ship_city is not UNSET:
            field_dict["ShipCity"] = ship_city
        if ship_county is not UNSET:
            field_dict["ShipCounty"] = ship_county
        if ship_state is not UNSET:
            field_dict["ShipState"] = ship_state
        if ship_post is not UNSET:
            field_dict["ShipPost"] = ship_post
        if ship_phone_1 is not UNSET:
            field_dict["ShipPhone1"] = ship_phone_1
        if cus_pur_nbr is not UNSET:
            field_dict["CusPurNbr"] = cus_pur_nbr
        if email is not UNSET:
            field_dict["Email"] = email
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_id_spn is not UNSET:
            field_dict["EmpIdSpn"] = emp_id_spn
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
        if bill_cus_id is not UNSET:
            field_dict["BillCusId"] = bill_cus_id
        if bill_cus_name is not UNSET:
            field_dict["BillCusName"] = bill_cus_name
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if shp_id is not UNSET:
            field_dict["ShpId"] = shp_id
        if fob is not UNSET:
            field_dict["FOB"] = fob
        if waybill_num is not UNSET:
            field_dict["WaybillNum"] = waybill_num
        if date_ship is not UNSET:
            field_dict["DateShip"] = date_ship
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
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

        def _parse_ship_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ship_addr_1 = _parse_ship_addr_1(d.pop("ShipAddr1", UNSET))

        def _parse_ship_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ship_addr_2 = _parse_ship_addr_2(d.pop("ShipAddr2", UNSET))

        def _parse_ship_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ship_city = _parse_ship_city(d.pop("ShipCity", UNSET))

        def _parse_ship_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ship_county = _parse_ship_county(d.pop("ShipCounty", UNSET))

        def _parse_ship_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ship_state = _parse_ship_state(d.pop("ShipState", UNSET))

        def _parse_ship_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ship_post = _parse_ship_post(d.pop("ShipPost", UNSET))

        def _parse_ship_phone_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ship_phone_1 = _parse_ship_phone_1(d.pop("ShipPhone1", UNSET))

        def _parse_cus_pur_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_pur_nbr = _parse_cus_pur_nbr(d.pop("CusPurNbr", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("Email", UNSET))

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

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

        count_items = d.pop("CountItems", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        amt_subtotal = d.pop("AmtSubtotal", UNSET)

        amt_tax_1 = d.pop("AmtTax1", UNSET)

        amt_tax_2 = d.pop("AmtTax2", UNSET)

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

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        def _parse_shp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shp_id = _parse_shp_id(d.pop("ShpId", UNSET))

        def _parse_fob(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fob = _parse_fob(d.pop("FOB", UNSET))

        def _parse_waybill_num(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        waybill_num = _parse_waybill_num(d.pop("WaybillNum", UNSET))

        _date_ship = d.pop("DateShip", UNSET)
        date_ship: datetime.datetime | Unset
        if isinstance(_date_ship, Unset):
            date_ship = UNSET
        else:
            date_ship = isoparse(_date_ship)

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

        ptsls = cls(
            id=id,
            sls_typ_id=sls_typ_id,
            cus_id=cus_id,
            cus_name=cus_name,
            ship_addr_1=ship_addr_1,
            ship_addr_2=ship_addr_2,
            ship_city=ship_city,
            ship_county=ship_county,
            ship_state=ship_state,
            ship_post=ship_post,
            ship_phone_1=ship_phone_1,
            cus_pur_nbr=cus_pur_nbr,
            email=email,
            tax_id=tax_id,
            emp_id=emp_id,
            emp_id_spn=emp_id_spn,
            count_items=count_items,
            amt_cost=amt_cost,
            amt_subtotal=amt_subtotal,
            amt_tax_1=amt_tax_1,
            amt_tax_2=amt_tax_2,
            bill_cus_id=bill_cus_id,
            bill_cus_name=bill_cus_name,
            trm_id=trm_id,
            shp_id=shp_id,
            fob=fob,
            waybill_num=waybill_num,
            date_ship=date_ship,
            unt_id=unt_id,
            vin=vin,
            je_id=je_id,
            posted=posted,
            date_create=date_create,
            date_update=date_update,
            date_invoice=date_invoice,
            invoice_sls_id=invoice_sls_id,
            date_due=date_due,
            date_disc=date_disc,
            amt_disc=amt_disc,
            estimate=estimate,
            estimate_sls_id=estimate_sls_id,
            date_expire=date_expire,
            status=status,
            brn_id=brn_id,
            ts=ts,
        )

        return ptsls

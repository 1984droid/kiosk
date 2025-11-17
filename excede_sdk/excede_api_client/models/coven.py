from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COVEN")


@_attrs_define
class COVEN:
    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    name_first: None | str | Unset = UNSET
    name_middle: None | str | Unset = UNSET
    name_last: None | str | Unset = UNSET
    addr_1: None | str | Unset = UNSET
    addr_2: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    county: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    post: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    phone_1: None | str | Unset = UNSET
    phone_2: None | str | Unset = UNSET
    fax: None | str | Unset = UNSET
    contact: None | str | Unset = UNSET
    bill_addr_1: None | str | Unset = UNSET
    bill_addr_2: None | str | Unset = UNSET
    bill_city: None | str | Unset = UNSET
    bill_county: None | str | Unset = UNSET
    bill_state: None | str | Unset = UNSET
    bill_post: None | str | Unset = UNSET
    bill_country: None | str | Unset = UNSET
    bill_phone_1: None | str | Unset = UNSET
    bill_phone_2: None | str | Unset = UNSET
    bill_fax: None | str | Unset = UNSET
    bill_contact: None | str | Unset = UNSET
    bill_ven_id: None | str | Unset = UNSET
    dsb_typ_id: None | str | Unset = UNSET
    mem_typ_id: None | str | Unset = UNSET
    rec_typ_id: None | str | Unset = UNSET
    pt_pur_typ_id: None | str | Unset = UNSET
    sv_pur_typ_id: None | str | Unset = UNSET
    vh_pur_typ_id: None | str | Unset = UNSET
    fl_pur_typ_id: None | str | Unset = UNSET
    acct_nbr: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    typ: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    type_1099: int | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    ssn: None | str | Unset = UNSET
    core_invoice_reqd: int | Unset = UNSET
    inactive: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_invoice: datetime.datetime | Unset = UNSET
    amt_invoice: float | Unset = UNSET
    date_payment: datetime.datetime | Unset = UNSET
    amt_payment: float | Unset = UNSET
    check_number: None | str | Unset = UNSET
    not_id: int | Unset = UNSET
    company: int | Unset = UNSET
    ven_misc_1: None | str | Unset = UNSET
    ven_misc_2: None | str | Unset = UNSET
    ven_misc_3: None | str | Unset = UNSET
    ven_misc_4: None | str | Unset = UNSET
    ven_misc_5: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        name_first: None | str | Unset
        if isinstance(self.name_first, Unset):
            name_first = UNSET
        else:
            name_first = self.name_first

        name_middle: None | str | Unset
        if isinstance(self.name_middle, Unset):
            name_middle = UNSET
        else:
            name_middle = self.name_middle

        name_last: None | str | Unset
        if isinstance(self.name_last, Unset):
            name_last = UNSET
        else:
            name_last = self.name_last

        addr_1: None | str | Unset
        if isinstance(self.addr_1, Unset):
            addr_1 = UNSET
        else:
            addr_1 = self.addr_1

        addr_2: None | str | Unset
        if isinstance(self.addr_2, Unset):
            addr_2 = UNSET
        else:
            addr_2 = self.addr_2

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        county: None | str | Unset
        if isinstance(self.county, Unset):
            county = UNSET
        else:
            county = self.county

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        post: None | str | Unset
        if isinstance(self.post, Unset):
            post = UNSET
        else:
            post = self.post

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        phone_1: None | str | Unset
        if isinstance(self.phone_1, Unset):
            phone_1 = UNSET
        else:
            phone_1 = self.phone_1

        phone_2: None | str | Unset
        if isinstance(self.phone_2, Unset):
            phone_2 = UNSET
        else:
            phone_2 = self.phone_2

        fax: None | str | Unset
        if isinstance(self.fax, Unset):
            fax = UNSET
        else:
            fax = self.fax

        contact: None | str | Unset
        if isinstance(self.contact, Unset):
            contact = UNSET
        else:
            contact = self.contact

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

        bill_country: None | str | Unset
        if isinstance(self.bill_country, Unset):
            bill_country = UNSET
        else:
            bill_country = self.bill_country

        bill_phone_1: None | str | Unset
        if isinstance(self.bill_phone_1, Unset):
            bill_phone_1 = UNSET
        else:
            bill_phone_1 = self.bill_phone_1

        bill_phone_2: None | str | Unset
        if isinstance(self.bill_phone_2, Unset):
            bill_phone_2 = UNSET
        else:
            bill_phone_2 = self.bill_phone_2

        bill_fax: None | str | Unset
        if isinstance(self.bill_fax, Unset):
            bill_fax = UNSET
        else:
            bill_fax = self.bill_fax

        bill_contact: None | str | Unset
        if isinstance(self.bill_contact, Unset):
            bill_contact = UNSET
        else:
            bill_contact = self.bill_contact

        bill_ven_id: None | str | Unset
        if isinstance(self.bill_ven_id, Unset):
            bill_ven_id = UNSET
        else:
            bill_ven_id = self.bill_ven_id

        dsb_typ_id: None | str | Unset
        if isinstance(self.dsb_typ_id, Unset):
            dsb_typ_id = UNSET
        else:
            dsb_typ_id = self.dsb_typ_id

        mem_typ_id: None | str | Unset
        if isinstance(self.mem_typ_id, Unset):
            mem_typ_id = UNSET
        else:
            mem_typ_id = self.mem_typ_id

        rec_typ_id: None | str | Unset
        if isinstance(self.rec_typ_id, Unset):
            rec_typ_id = UNSET
        else:
            rec_typ_id = self.rec_typ_id

        pt_pur_typ_id: None | str | Unset
        if isinstance(self.pt_pur_typ_id, Unset):
            pt_pur_typ_id = UNSET
        else:
            pt_pur_typ_id = self.pt_pur_typ_id

        sv_pur_typ_id: None | str | Unset
        if isinstance(self.sv_pur_typ_id, Unset):
            sv_pur_typ_id = UNSET
        else:
            sv_pur_typ_id = self.sv_pur_typ_id

        vh_pur_typ_id: None | str | Unset
        if isinstance(self.vh_pur_typ_id, Unset):
            vh_pur_typ_id = UNSET
        else:
            vh_pur_typ_id = self.vh_pur_typ_id

        fl_pur_typ_id: None | str | Unset
        if isinstance(self.fl_pur_typ_id, Unset):
            fl_pur_typ_id = UNSET
        else:
            fl_pur_typ_id = self.fl_pur_typ_id

        acct_nbr: None | str | Unset
        if isinstance(self.acct_nbr, Unset):
            acct_nbr = UNSET
        else:
            acct_nbr = self.acct_nbr

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        typ: None | str | Unset
        if isinstance(self.typ, Unset):
            typ = UNSET
        else:
            typ = self.typ

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        type_1099 = self.type_1099

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        ssn: None | str | Unset
        if isinstance(self.ssn, Unset):
            ssn = UNSET
        else:
            ssn = self.ssn

        core_invoice_reqd = self.core_invoice_reqd

        inactive = self.inactive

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

        date_invoice: str | Unset = UNSET
        if not isinstance(self.date_invoice, Unset):
            date_invoice = self.date_invoice.isoformat()

        amt_invoice = self.amt_invoice

        date_payment: str | Unset = UNSET
        if not isinstance(self.date_payment, Unset):
            date_payment = self.date_payment.isoformat()

        amt_payment = self.amt_payment

        check_number: None | str | Unset
        if isinstance(self.check_number, Unset):
            check_number = UNSET
        else:
            check_number = self.check_number

        not_id = self.not_id

        company = self.company

        ven_misc_1: None | str | Unset
        if isinstance(self.ven_misc_1, Unset):
            ven_misc_1 = UNSET
        else:
            ven_misc_1 = self.ven_misc_1

        ven_misc_2: None | str | Unset
        if isinstance(self.ven_misc_2, Unset):
            ven_misc_2 = UNSET
        else:
            ven_misc_2 = self.ven_misc_2

        ven_misc_3: None | str | Unset
        if isinstance(self.ven_misc_3, Unset):
            ven_misc_3 = UNSET
        else:
            ven_misc_3 = self.ven_misc_3

        ven_misc_4: None | str | Unset
        if isinstance(self.ven_misc_4, Unset):
            ven_misc_4 = UNSET
        else:
            ven_misc_4 = self.ven_misc_4

        ven_misc_5: None | str | Unset
        if isinstance(self.ven_misc_5, Unset):
            ven_misc_5 = UNSET
        else:
            ven_misc_5 = self.ven_misc_5

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if name is not UNSET:
            field_dict["Name"] = name
        if name_first is not UNSET:
            field_dict["NameFirst"] = name_first
        if name_middle is not UNSET:
            field_dict["NameMiddle"] = name_middle
        if name_last is not UNSET:
            field_dict["NameLast"] = name_last
        if addr_1 is not UNSET:
            field_dict["Addr1"] = addr_1
        if addr_2 is not UNSET:
            field_dict["Addr2"] = addr_2
        if city is not UNSET:
            field_dict["City"] = city
        if county is not UNSET:
            field_dict["County"] = county
        if state is not UNSET:
            field_dict["State"] = state
        if post is not UNSET:
            field_dict["Post"] = post
        if country is not UNSET:
            field_dict["Country"] = country
        if phone_1 is not UNSET:
            field_dict["Phone1"] = phone_1
        if phone_2 is not UNSET:
            field_dict["Phone2"] = phone_2
        if fax is not UNSET:
            field_dict["Fax"] = fax
        if contact is not UNSET:
            field_dict["Contact"] = contact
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
        if bill_country is not UNSET:
            field_dict["BillCountry"] = bill_country
        if bill_phone_1 is not UNSET:
            field_dict["BillPhone1"] = bill_phone_1
        if bill_phone_2 is not UNSET:
            field_dict["BillPhone2"] = bill_phone_2
        if bill_fax is not UNSET:
            field_dict["BillFax"] = bill_fax
        if bill_contact is not UNSET:
            field_dict["BillContact"] = bill_contact
        if bill_ven_id is not UNSET:
            field_dict["BillVenId"] = bill_ven_id
        if dsb_typ_id is not UNSET:
            field_dict["DsbTypId"] = dsb_typ_id
        if mem_typ_id is not UNSET:
            field_dict["MemTypId"] = mem_typ_id
        if rec_typ_id is not UNSET:
            field_dict["RecTypId"] = rec_typ_id
        if pt_pur_typ_id is not UNSET:
            field_dict["PtPurTypId"] = pt_pur_typ_id
        if sv_pur_typ_id is not UNSET:
            field_dict["SvPurTypId"] = sv_pur_typ_id
        if vh_pur_typ_id is not UNSET:
            field_dict["VhPurTypId"] = vh_pur_typ_id
        if fl_pur_typ_id is not UNSET:
            field_dict["FlPurTypId"] = fl_pur_typ_id
        if acct_nbr is not UNSET:
            field_dict["AcctNbr"] = acct_nbr
        if email is not UNSET:
            field_dict["Email"] = email
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if type_1099 is not UNSET:
            field_dict["Type1099"] = type_1099
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if ssn is not UNSET:
            field_dict["Ssn"] = ssn
        if core_invoice_reqd is not UNSET:
            field_dict["CoreInvoiceReqd"] = core_invoice_reqd
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_invoice is not UNSET:
            field_dict["DateInvoice"] = date_invoice
        if amt_invoice is not UNSET:
            field_dict["AmtInvoice"] = amt_invoice
        if date_payment is not UNSET:
            field_dict["DatePayment"] = date_payment
        if amt_payment is not UNSET:
            field_dict["AmtPayment"] = amt_payment
        if check_number is not UNSET:
            field_dict["CheckNumber"] = check_number
        if not_id is not UNSET:
            field_dict["NotId"] = not_id
        if company is not UNSET:
            field_dict["Company"] = company
        if ven_misc_1 is not UNSET:
            field_dict["VenMisc1"] = ven_misc_1
        if ven_misc_2 is not UNSET:
            field_dict["VenMisc2"] = ven_misc_2
        if ven_misc_3 is not UNSET:
            field_dict["VenMisc3"] = ven_misc_3
        if ven_misc_4 is not UNSET:
            field_dict["VenMisc4"] = ven_misc_4
        if ven_misc_5 is not UNSET:
            field_dict["VenMisc5"] = ven_misc_5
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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_name_first(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_first = _parse_name_first(d.pop("NameFirst", UNSET))

        def _parse_name_middle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_middle = _parse_name_middle(d.pop("NameMiddle", UNSET))

        def _parse_name_last(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_last = _parse_name_last(d.pop("NameLast", UNSET))

        def _parse_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        addr_1 = _parse_addr_1(d.pop("Addr1", UNSET))

        def _parse_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        addr_2 = _parse_addr_2(d.pop("Addr2", UNSET))

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("City", UNSET))

        def _parse_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        county = _parse_county(d.pop("County", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("State", UNSET))

        def _parse_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        post = _parse_post(d.pop("Post", UNSET))

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("Country", UNSET))

        def _parse_phone_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_1 = _parse_phone_1(d.pop("Phone1", UNSET))

        def _parse_phone_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_2 = _parse_phone_2(d.pop("Phone2", UNSET))

        def _parse_fax(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fax = _parse_fax(d.pop("Fax", UNSET))

        def _parse_contact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact = _parse_contact(d.pop("Contact", UNSET))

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

        def _parse_bill_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_country = _parse_bill_country(d.pop("BillCountry", UNSET))

        def _parse_bill_phone_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_phone_1 = _parse_bill_phone_1(d.pop("BillPhone1", UNSET))

        def _parse_bill_phone_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_phone_2 = _parse_bill_phone_2(d.pop("BillPhone2", UNSET))

        def _parse_bill_fax(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_fax = _parse_bill_fax(d.pop("BillFax", UNSET))

        def _parse_bill_contact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_contact = _parse_bill_contact(d.pop("BillContact", UNSET))

        def _parse_bill_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_ven_id = _parse_bill_ven_id(d.pop("BillVenId", UNSET))

        def _parse_dsb_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dsb_typ_id = _parse_dsb_typ_id(d.pop("DsbTypId", UNSET))

        def _parse_mem_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mem_typ_id = _parse_mem_typ_id(d.pop("MemTypId", UNSET))

        def _parse_rec_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rec_typ_id = _parse_rec_typ_id(d.pop("RecTypId", UNSET))

        def _parse_pt_pur_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_pur_typ_id = _parse_pt_pur_typ_id(d.pop("PtPurTypId", UNSET))

        def _parse_sv_pur_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sv_pur_typ_id = _parse_sv_pur_typ_id(d.pop("SvPurTypId", UNSET))

        def _parse_vh_pur_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vh_pur_typ_id = _parse_vh_pur_typ_id(d.pop("VhPurTypId", UNSET))

        def _parse_fl_pur_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fl_pur_typ_id = _parse_fl_pur_typ_id(d.pop("FlPurTypId", UNSET))

        def _parse_acct_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acct_nbr = _parse_acct_nbr(d.pop("AcctNbr", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("Email", UNSET))

        def _parse_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ = _parse_typ(d.pop("Typ", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        type_1099 = d.pop("Type1099", UNSET)

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        def _parse_ssn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssn = _parse_ssn(d.pop("Ssn", UNSET))

        core_invoice_reqd = d.pop("CoreInvoiceReqd", UNSET)

        inactive = d.pop("Inactive", UNSET)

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

        _date_invoice = d.pop("DateInvoice", UNSET)
        date_invoice: datetime.datetime | Unset
        if isinstance(_date_invoice, Unset):
            date_invoice = UNSET
        else:
            date_invoice = isoparse(_date_invoice)

        amt_invoice = d.pop("AmtInvoice", UNSET)

        _date_payment = d.pop("DatePayment", UNSET)
        date_payment: datetime.datetime | Unset
        if isinstance(_date_payment, Unset):
            date_payment = UNSET
        else:
            date_payment = isoparse(_date_payment)

        amt_payment = d.pop("AmtPayment", UNSET)

        def _parse_check_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_number = _parse_check_number(d.pop("CheckNumber", UNSET))

        not_id = d.pop("NotId", UNSET)

        company = d.pop("Company", UNSET)

        def _parse_ven_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_1 = _parse_ven_misc_1(d.pop("VenMisc1", UNSET))

        def _parse_ven_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_2 = _parse_ven_misc_2(d.pop("VenMisc2", UNSET))

        def _parse_ven_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_3 = _parse_ven_misc_3(d.pop("VenMisc3", UNSET))

        def _parse_ven_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_4 = _parse_ven_misc_4(d.pop("VenMisc4", UNSET))

        def _parse_ven_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_misc_5 = _parse_ven_misc_5(d.pop("VenMisc5", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        coven = cls(
            id=id,
            name=name,
            name_first=name_first,
            name_middle=name_middle,
            name_last=name_last,
            addr_1=addr_1,
            addr_2=addr_2,
            city=city,
            county=county,
            state=state,
            post=post,
            country=country,
            phone_1=phone_1,
            phone_2=phone_2,
            fax=fax,
            contact=contact,
            bill_addr_1=bill_addr_1,
            bill_addr_2=bill_addr_2,
            bill_city=bill_city,
            bill_county=bill_county,
            bill_state=bill_state,
            bill_post=bill_post,
            bill_country=bill_country,
            bill_phone_1=bill_phone_1,
            bill_phone_2=bill_phone_2,
            bill_fax=bill_fax,
            bill_contact=bill_contact,
            bill_ven_id=bill_ven_id,
            dsb_typ_id=dsb_typ_id,
            mem_typ_id=mem_typ_id,
            rec_typ_id=rec_typ_id,
            pt_pur_typ_id=pt_pur_typ_id,
            sv_pur_typ_id=sv_pur_typ_id,
            vh_pur_typ_id=vh_pur_typ_id,
            fl_pur_typ_id=fl_pur_typ_id,
            acct_nbr=acct_nbr,
            email=email,
            typ=typ,
            trm_id=trm_id,
            type_1099=type_1099,
            tax_id=tax_id,
            ssn=ssn,
            core_invoice_reqd=core_invoice_reqd,
            inactive=inactive,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            date_invoice=date_invoice,
            amt_invoice=amt_invoice,
            date_payment=date_payment,
            amt_payment=amt_payment,
            check_number=check_number,
            not_id=not_id,
            company=company,
            ven_misc_1=ven_misc_1,
            ven_misc_2=ven_misc_2,
            ven_misc_3=ven_misc_3,
            ven_misc_4=ven_misc_4,
            ven_misc_5=ven_misc_5,
            ts=ts,
        )

        return coven

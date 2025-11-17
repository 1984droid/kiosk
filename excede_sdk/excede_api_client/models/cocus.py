from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCUS")


@_attrs_define
class COCUS:
    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    name_first: None | str | Unset = UNSET
    name_middle: None | str | Unset = UNSET
    name_last: None | str | Unset = UNSET
    name_nick: None | str | Unset = UNSET
    name_spouse: None | str | Unset = UNSET
    addr_1: None | str | Unset = UNSET
    addr_2: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    county: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    post: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    bill_cus_id: None | str | Unset = UNSET
    bill_addr_1: None | str | Unset = UNSET
    bill_addr_2: None | str | Unset = UNSET
    bill_city: None | str | Unset = UNSET
    bill_county: None | str | Unset = UNSET
    bill_state: None | str | Unset = UNSET
    bill_post: None | str | Unset = UNSET
    bill_country: None | str | Unset = UNSET
    phone_home: None | str | Unset = UNSET
    phone_work: None | str | Unset = UNSET
    phone_other: None | str | Unset = UNSET
    phone_fax: None | str | Unset = UNSET
    contact: None | str | Unset = UNSET
    do_not_call_phone_home: int | Unset = UNSET
    do_not_call_phone_work: int | Unset = UNSET
    do_not_call_phone_other: int | Unset = UNSET
    date_do_not_call: datetime.datetime | Unset = UNSET
    email_home: None | str | Unset = UNSET
    email_work: None | str | Unset = UNSET
    email_other: None | str | Unset = UNSET
    epassword: None | str | Unset = UNSET
    typ: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    card_nbr: None | str | Unset = UNSET
    shp_id: None | str | Unset = UNSET
    pt_tax_id: None | str | Unset = UNSET
    sv_tax_id: None | str | Unset = UNSET
    vh_tax_id: None | str | Unset = UNSET
    emp_id_spn: None | str | Unset = UNSET
    ssn: None | str | Unset = UNSET
    ssn_spouse: None | str | Unset = UNSET
    date_birth: datetime.datetime | Unset = UNSET
    date_birth_spouse: datetime.datetime | Unset = UNSET
    dsb_typ_id: None | str | Unset = UNSET
    mem_typ_id: None | str | Unset = UNSET
    rec_typ_id: None | str | Unset = UNSET
    pt_sls_typ_id: None | str | Unset = UNSET
    sv_sls_typ_id: None | str | Unset = UNSET
    vh_sls_typ_id: None | str | Unset = UNSET
    fl_sls_typ_id: None | str | Unset = UNSET
    pri_id_oride: None | str | Unset = UNSET
    pri_id_base: None | str | Unset = UNSET
    allow_special_pri: int | Unset = UNSET
    pur_reqd: int | Unset = UNSET
    pur_nbr: None | str | Unset = UNSET
    core_invoice_reqd: int | Unset = UNSET
    inactive: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_invoice: datetime.datetime | Unset = UNSET
    amt_invoice: float | Unset = UNSET
    date_payment: datetime.datetime | Unset = UNSET
    amt_payment: float | Unset = UNSET
    days_payment_avg: int | Unset = UNSET
    cutoff_by_cr_limit: int | Unset = UNSET
    cutoff_by_aged: int | Unset = UNSET
    cutoff_aged_period: int | Unset = UNSET
    amt_cr_limit: float | Unset = UNSET
    amt_cr_limit_invoice: float | Unset = UNSET
    statement_reqd: int | Unset = UNSET
    date_statement: datetime.datetime | Unset = UNSET
    allow_finance_chg: int | Unset = UNSET
    amt_aged_0: float | Unset = UNSET
    amt_aged_1_to_30: float | Unset = UNSET
    amt_aged_31_to_60: float | Unset = UNSET
    amt_aged_61_to_90: float | Unset = UNSET
    amt_aged_over_90: float | Unset = UNSET
    amt_bal_open: float | Unset = UNSET
    amt_bal_account: float | Unset = UNSET
    not_id: int | Unset = UNSET
    company: int | Unset = UNSET
    cus_misc_1: None | str | Unset = UNSET
    cus_misc_2: None | str | Unset = UNSET
    cus_misc_3: None | str | Unset = UNSET
    cus_misc_4: None | str | Unset = UNSET
    cus_misc_5: None | str | Unset = UNSET
    cus_misc_6: None | str | Unset = UNSET
    cus_misc_7: None | str | Unset = UNSET
    cus_misc_8: None | str | Unset = UNSET
    cus_misc_9: None | str | Unset = UNSET
    cus_misc_10: None | str | Unset = UNSET
    cus_misc_11: None | str | Unset = UNSET
    cus_misc_12: None | str | Unset = UNSET
    cus_misc_13: None | str | Unset = UNSET
    cus_misc_14: None | str | Unset = UNSET
    cus_misc_15: None | str | Unset = UNSET
    cus_misc_16: None | str | Unset = UNSET
    cus_misc_17: None | str | Unset = UNSET
    cus_misc_18: None | str | Unset = UNSET
    cus_misc_19: None | str | Unset = UNSET
    cus_misc_20: None | str | Unset = UNSET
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

        name_nick: None | str | Unset
        if isinstance(self.name_nick, Unset):
            name_nick = UNSET
        else:
            name_nick = self.name_nick

        name_spouse: None | str | Unset
        if isinstance(self.name_spouse, Unset):
            name_spouse = UNSET
        else:
            name_spouse = self.name_spouse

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

        bill_cus_id: None | str | Unset
        if isinstance(self.bill_cus_id, Unset):
            bill_cus_id = UNSET
        else:
            bill_cus_id = self.bill_cus_id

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

        phone_home: None | str | Unset
        if isinstance(self.phone_home, Unset):
            phone_home = UNSET
        else:
            phone_home = self.phone_home

        phone_work: None | str | Unset
        if isinstance(self.phone_work, Unset):
            phone_work = UNSET
        else:
            phone_work = self.phone_work

        phone_other: None | str | Unset
        if isinstance(self.phone_other, Unset):
            phone_other = UNSET
        else:
            phone_other = self.phone_other

        phone_fax: None | str | Unset
        if isinstance(self.phone_fax, Unset):
            phone_fax = UNSET
        else:
            phone_fax = self.phone_fax

        contact: None | str | Unset
        if isinstance(self.contact, Unset):
            contact = UNSET
        else:
            contact = self.contact

        do_not_call_phone_home = self.do_not_call_phone_home

        do_not_call_phone_work = self.do_not_call_phone_work

        do_not_call_phone_other = self.do_not_call_phone_other

        date_do_not_call: str | Unset = UNSET
        if not isinstance(self.date_do_not_call, Unset):
            date_do_not_call = self.date_do_not_call.isoformat()

        email_home: None | str | Unset
        if isinstance(self.email_home, Unset):
            email_home = UNSET
        else:
            email_home = self.email_home

        email_work: None | str | Unset
        if isinstance(self.email_work, Unset):
            email_work = UNSET
        else:
            email_work = self.email_work

        email_other: None | str | Unset
        if isinstance(self.email_other, Unset):
            email_other = UNSET
        else:
            email_other = self.email_other

        epassword: None | str | Unset
        if isinstance(self.epassword, Unset):
            epassword = UNSET
        else:
            epassword = self.epassword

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

        card_nbr: None | str | Unset
        if isinstance(self.card_nbr, Unset):
            card_nbr = UNSET
        else:
            card_nbr = self.card_nbr

        shp_id: None | str | Unset
        if isinstance(self.shp_id, Unset):
            shp_id = UNSET
        else:
            shp_id = self.shp_id

        pt_tax_id: None | str | Unset
        if isinstance(self.pt_tax_id, Unset):
            pt_tax_id = UNSET
        else:
            pt_tax_id = self.pt_tax_id

        sv_tax_id: None | str | Unset
        if isinstance(self.sv_tax_id, Unset):
            sv_tax_id = UNSET
        else:
            sv_tax_id = self.sv_tax_id

        vh_tax_id: None | str | Unset
        if isinstance(self.vh_tax_id, Unset):
            vh_tax_id = UNSET
        else:
            vh_tax_id = self.vh_tax_id

        emp_id_spn: None | str | Unset
        if isinstance(self.emp_id_spn, Unset):
            emp_id_spn = UNSET
        else:
            emp_id_spn = self.emp_id_spn

        ssn: None | str | Unset
        if isinstance(self.ssn, Unset):
            ssn = UNSET
        else:
            ssn = self.ssn

        ssn_spouse: None | str | Unset
        if isinstance(self.ssn_spouse, Unset):
            ssn_spouse = UNSET
        else:
            ssn_spouse = self.ssn_spouse

        date_birth: str | Unset = UNSET
        if not isinstance(self.date_birth, Unset):
            date_birth = self.date_birth.isoformat()

        date_birth_spouse: str | Unset = UNSET
        if not isinstance(self.date_birth_spouse, Unset):
            date_birth_spouse = self.date_birth_spouse.isoformat()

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

        pt_sls_typ_id: None | str | Unset
        if isinstance(self.pt_sls_typ_id, Unset):
            pt_sls_typ_id = UNSET
        else:
            pt_sls_typ_id = self.pt_sls_typ_id

        sv_sls_typ_id: None | str | Unset
        if isinstance(self.sv_sls_typ_id, Unset):
            sv_sls_typ_id = UNSET
        else:
            sv_sls_typ_id = self.sv_sls_typ_id

        vh_sls_typ_id: None | str | Unset
        if isinstance(self.vh_sls_typ_id, Unset):
            vh_sls_typ_id = UNSET
        else:
            vh_sls_typ_id = self.vh_sls_typ_id

        fl_sls_typ_id: None | str | Unset
        if isinstance(self.fl_sls_typ_id, Unset):
            fl_sls_typ_id = UNSET
        else:
            fl_sls_typ_id = self.fl_sls_typ_id

        pri_id_oride: None | str | Unset
        if isinstance(self.pri_id_oride, Unset):
            pri_id_oride = UNSET
        else:
            pri_id_oride = self.pri_id_oride

        pri_id_base: None | str | Unset
        if isinstance(self.pri_id_base, Unset):
            pri_id_base = UNSET
        else:
            pri_id_base = self.pri_id_base

        allow_special_pri = self.allow_special_pri

        pur_reqd = self.pur_reqd

        pur_nbr: None | str | Unset
        if isinstance(self.pur_nbr, Unset):
            pur_nbr = UNSET
        else:
            pur_nbr = self.pur_nbr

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

        days_payment_avg = self.days_payment_avg

        cutoff_by_cr_limit = self.cutoff_by_cr_limit

        cutoff_by_aged = self.cutoff_by_aged

        cutoff_aged_period = self.cutoff_aged_period

        amt_cr_limit = self.amt_cr_limit

        amt_cr_limit_invoice = self.amt_cr_limit_invoice

        statement_reqd = self.statement_reqd

        date_statement: str | Unset = UNSET
        if not isinstance(self.date_statement, Unset):
            date_statement = self.date_statement.isoformat()

        allow_finance_chg = self.allow_finance_chg

        amt_aged_0 = self.amt_aged_0

        amt_aged_1_to_30 = self.amt_aged_1_to_30

        amt_aged_31_to_60 = self.amt_aged_31_to_60

        amt_aged_61_to_90 = self.amt_aged_61_to_90

        amt_aged_over_90 = self.amt_aged_over_90

        amt_bal_open = self.amt_bal_open

        amt_bal_account = self.amt_bal_account

        not_id = self.not_id

        company = self.company

        cus_misc_1: None | str | Unset
        if isinstance(self.cus_misc_1, Unset):
            cus_misc_1 = UNSET
        else:
            cus_misc_1 = self.cus_misc_1

        cus_misc_2: None | str | Unset
        if isinstance(self.cus_misc_2, Unset):
            cus_misc_2 = UNSET
        else:
            cus_misc_2 = self.cus_misc_2

        cus_misc_3: None | str | Unset
        if isinstance(self.cus_misc_3, Unset):
            cus_misc_3 = UNSET
        else:
            cus_misc_3 = self.cus_misc_3

        cus_misc_4: None | str | Unset
        if isinstance(self.cus_misc_4, Unset):
            cus_misc_4 = UNSET
        else:
            cus_misc_4 = self.cus_misc_4

        cus_misc_5: None | str | Unset
        if isinstance(self.cus_misc_5, Unset):
            cus_misc_5 = UNSET
        else:
            cus_misc_5 = self.cus_misc_5

        cus_misc_6: None | str | Unset
        if isinstance(self.cus_misc_6, Unset):
            cus_misc_6 = UNSET
        else:
            cus_misc_6 = self.cus_misc_6

        cus_misc_7: None | str | Unset
        if isinstance(self.cus_misc_7, Unset):
            cus_misc_7 = UNSET
        else:
            cus_misc_7 = self.cus_misc_7

        cus_misc_8: None | str | Unset
        if isinstance(self.cus_misc_8, Unset):
            cus_misc_8 = UNSET
        else:
            cus_misc_8 = self.cus_misc_8

        cus_misc_9: None | str | Unset
        if isinstance(self.cus_misc_9, Unset):
            cus_misc_9 = UNSET
        else:
            cus_misc_9 = self.cus_misc_9

        cus_misc_10: None | str | Unset
        if isinstance(self.cus_misc_10, Unset):
            cus_misc_10 = UNSET
        else:
            cus_misc_10 = self.cus_misc_10

        cus_misc_11: None | str | Unset
        if isinstance(self.cus_misc_11, Unset):
            cus_misc_11 = UNSET
        else:
            cus_misc_11 = self.cus_misc_11

        cus_misc_12: None | str | Unset
        if isinstance(self.cus_misc_12, Unset):
            cus_misc_12 = UNSET
        else:
            cus_misc_12 = self.cus_misc_12

        cus_misc_13: None | str | Unset
        if isinstance(self.cus_misc_13, Unset):
            cus_misc_13 = UNSET
        else:
            cus_misc_13 = self.cus_misc_13

        cus_misc_14: None | str | Unset
        if isinstance(self.cus_misc_14, Unset):
            cus_misc_14 = UNSET
        else:
            cus_misc_14 = self.cus_misc_14

        cus_misc_15: None | str | Unset
        if isinstance(self.cus_misc_15, Unset):
            cus_misc_15 = UNSET
        else:
            cus_misc_15 = self.cus_misc_15

        cus_misc_16: None | str | Unset
        if isinstance(self.cus_misc_16, Unset):
            cus_misc_16 = UNSET
        else:
            cus_misc_16 = self.cus_misc_16

        cus_misc_17: None | str | Unset
        if isinstance(self.cus_misc_17, Unset):
            cus_misc_17 = UNSET
        else:
            cus_misc_17 = self.cus_misc_17

        cus_misc_18: None | str | Unset
        if isinstance(self.cus_misc_18, Unset):
            cus_misc_18 = UNSET
        else:
            cus_misc_18 = self.cus_misc_18

        cus_misc_19: None | str | Unset
        if isinstance(self.cus_misc_19, Unset):
            cus_misc_19 = UNSET
        else:
            cus_misc_19 = self.cus_misc_19

        cus_misc_20: None | str | Unset
        if isinstance(self.cus_misc_20, Unset):
            cus_misc_20 = UNSET
        else:
            cus_misc_20 = self.cus_misc_20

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
        if name_nick is not UNSET:
            field_dict["NameNick"] = name_nick
        if name_spouse is not UNSET:
            field_dict["NameSpouse"] = name_spouse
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
        if bill_cus_id is not UNSET:
            field_dict["BillCusId"] = bill_cus_id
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
        if phone_home is not UNSET:
            field_dict["PhoneHome"] = phone_home
        if phone_work is not UNSET:
            field_dict["PhoneWork"] = phone_work
        if phone_other is not UNSET:
            field_dict["PhoneOther"] = phone_other
        if phone_fax is not UNSET:
            field_dict["PhoneFax"] = phone_fax
        if contact is not UNSET:
            field_dict["Contact"] = contact
        if do_not_call_phone_home is not UNSET:
            field_dict["DoNotCallPhoneHome"] = do_not_call_phone_home
        if do_not_call_phone_work is not UNSET:
            field_dict["DoNotCallPhoneWork"] = do_not_call_phone_work
        if do_not_call_phone_other is not UNSET:
            field_dict["DoNotCallPhoneOther"] = do_not_call_phone_other
        if date_do_not_call is not UNSET:
            field_dict["DateDoNotCall"] = date_do_not_call
        if email_home is not UNSET:
            field_dict["EmailHome"] = email_home
        if email_work is not UNSET:
            field_dict["EmailWork"] = email_work
        if email_other is not UNSET:
            field_dict["EmailOther"] = email_other
        if epassword is not UNSET:
            field_dict["Epassword"] = epassword
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if card_nbr is not UNSET:
            field_dict["CardNbr"] = card_nbr
        if shp_id is not UNSET:
            field_dict["ShpId"] = shp_id
        if pt_tax_id is not UNSET:
            field_dict["PtTaxId"] = pt_tax_id
        if sv_tax_id is not UNSET:
            field_dict["SvTaxId"] = sv_tax_id
        if vh_tax_id is not UNSET:
            field_dict["VhTaxId"] = vh_tax_id
        if emp_id_spn is not UNSET:
            field_dict["EmpIdSpn"] = emp_id_spn
        if ssn is not UNSET:
            field_dict["Ssn"] = ssn
        if ssn_spouse is not UNSET:
            field_dict["SsnSpouse"] = ssn_spouse
        if date_birth is not UNSET:
            field_dict["DateBirth"] = date_birth
        if date_birth_spouse is not UNSET:
            field_dict["DateBirthSpouse"] = date_birth_spouse
        if dsb_typ_id is not UNSET:
            field_dict["DsbTypId"] = dsb_typ_id
        if mem_typ_id is not UNSET:
            field_dict["MemTypId"] = mem_typ_id
        if rec_typ_id is not UNSET:
            field_dict["RecTypId"] = rec_typ_id
        if pt_sls_typ_id is not UNSET:
            field_dict["PtSlsTypId"] = pt_sls_typ_id
        if sv_sls_typ_id is not UNSET:
            field_dict["SvSlsTypId"] = sv_sls_typ_id
        if vh_sls_typ_id is not UNSET:
            field_dict["VhSlsTypId"] = vh_sls_typ_id
        if fl_sls_typ_id is not UNSET:
            field_dict["FlSlsTypId"] = fl_sls_typ_id
        if pri_id_oride is not UNSET:
            field_dict["PriIdOride"] = pri_id_oride
        if pri_id_base is not UNSET:
            field_dict["PriIdBase"] = pri_id_base
        if allow_special_pri is not UNSET:
            field_dict["AllowSpecialPri"] = allow_special_pri
        if pur_reqd is not UNSET:
            field_dict["PurReqd"] = pur_reqd
        if pur_nbr is not UNSET:
            field_dict["PurNbr"] = pur_nbr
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
        if days_payment_avg is not UNSET:
            field_dict["DaysPaymentAvg"] = days_payment_avg
        if cutoff_by_cr_limit is not UNSET:
            field_dict["CutoffByCrLimit"] = cutoff_by_cr_limit
        if cutoff_by_aged is not UNSET:
            field_dict["CutoffByAged"] = cutoff_by_aged
        if cutoff_aged_period is not UNSET:
            field_dict["CutoffAgedPeriod"] = cutoff_aged_period
        if amt_cr_limit is not UNSET:
            field_dict["AmtCrLimit"] = amt_cr_limit
        if amt_cr_limit_invoice is not UNSET:
            field_dict["AmtCrLimitInvoice"] = amt_cr_limit_invoice
        if statement_reqd is not UNSET:
            field_dict["StatementReqd"] = statement_reqd
        if date_statement is not UNSET:
            field_dict["DateStatement"] = date_statement
        if allow_finance_chg is not UNSET:
            field_dict["AllowFinanceChg"] = allow_finance_chg
        if amt_aged_0 is not UNSET:
            field_dict["AmtAged0"] = amt_aged_0
        if amt_aged_1_to_30 is not UNSET:
            field_dict["AmtAged1to30"] = amt_aged_1_to_30
        if amt_aged_31_to_60 is not UNSET:
            field_dict["AmtAged31to60"] = amt_aged_31_to_60
        if amt_aged_61_to_90 is not UNSET:
            field_dict["AmtAged61to90"] = amt_aged_61_to_90
        if amt_aged_over_90 is not UNSET:
            field_dict["AmtAgedOver90"] = amt_aged_over_90
        if amt_bal_open is not UNSET:
            field_dict["AmtBalOpen"] = amt_bal_open
        if amt_bal_account is not UNSET:
            field_dict["AmtBalAccount"] = amt_bal_account
        if not_id is not UNSET:
            field_dict["NotId"] = not_id
        if company is not UNSET:
            field_dict["Company"] = company
        if cus_misc_1 is not UNSET:
            field_dict["CusMisc1"] = cus_misc_1
        if cus_misc_2 is not UNSET:
            field_dict["CusMisc2"] = cus_misc_2
        if cus_misc_3 is not UNSET:
            field_dict["CusMisc3"] = cus_misc_3
        if cus_misc_4 is not UNSET:
            field_dict["CusMisc4"] = cus_misc_4
        if cus_misc_5 is not UNSET:
            field_dict["CusMisc5"] = cus_misc_5
        if cus_misc_6 is not UNSET:
            field_dict["CusMisc6"] = cus_misc_6
        if cus_misc_7 is not UNSET:
            field_dict["CusMisc7"] = cus_misc_7
        if cus_misc_8 is not UNSET:
            field_dict["CusMisc8"] = cus_misc_8
        if cus_misc_9 is not UNSET:
            field_dict["CusMisc9"] = cus_misc_9
        if cus_misc_10 is not UNSET:
            field_dict["CusMisc10"] = cus_misc_10
        if cus_misc_11 is not UNSET:
            field_dict["CusMisc11"] = cus_misc_11
        if cus_misc_12 is not UNSET:
            field_dict["CusMisc12"] = cus_misc_12
        if cus_misc_13 is not UNSET:
            field_dict["CusMisc13"] = cus_misc_13
        if cus_misc_14 is not UNSET:
            field_dict["CusMisc14"] = cus_misc_14
        if cus_misc_15 is not UNSET:
            field_dict["CusMisc15"] = cus_misc_15
        if cus_misc_16 is not UNSET:
            field_dict["CusMisc16"] = cus_misc_16
        if cus_misc_17 is not UNSET:
            field_dict["CusMisc17"] = cus_misc_17
        if cus_misc_18 is not UNSET:
            field_dict["CusMisc18"] = cus_misc_18
        if cus_misc_19 is not UNSET:
            field_dict["CusMisc19"] = cus_misc_19
        if cus_misc_20 is not UNSET:
            field_dict["CusMisc20"] = cus_misc_20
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

        def _parse_name_nick(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_nick = _parse_name_nick(d.pop("NameNick", UNSET))

        def _parse_name_spouse(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_spouse = _parse_name_spouse(d.pop("NameSpouse", UNSET))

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

        def _parse_bill_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bill_cus_id = _parse_bill_cus_id(d.pop("BillCusId", UNSET))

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

        def _parse_phone_home(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_home = _parse_phone_home(d.pop("PhoneHome", UNSET))

        def _parse_phone_work(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_work = _parse_phone_work(d.pop("PhoneWork", UNSET))

        def _parse_phone_other(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_other = _parse_phone_other(d.pop("PhoneOther", UNSET))

        def _parse_phone_fax(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_fax = _parse_phone_fax(d.pop("PhoneFax", UNSET))

        def _parse_contact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact = _parse_contact(d.pop("Contact", UNSET))

        do_not_call_phone_home = d.pop("DoNotCallPhoneHome", UNSET)

        do_not_call_phone_work = d.pop("DoNotCallPhoneWork", UNSET)

        do_not_call_phone_other = d.pop("DoNotCallPhoneOther", UNSET)

        _date_do_not_call = d.pop("DateDoNotCall", UNSET)
        date_do_not_call: datetime.datetime | Unset
        if isinstance(_date_do_not_call, Unset):
            date_do_not_call = UNSET
        else:
            date_do_not_call = isoparse(_date_do_not_call)

        def _parse_email_home(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_home = _parse_email_home(d.pop("EmailHome", UNSET))

        def _parse_email_work(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_work = _parse_email_work(d.pop("EmailWork", UNSET))

        def _parse_email_other(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_other = _parse_email_other(d.pop("EmailOther", UNSET))

        def _parse_epassword(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        epassword = _parse_epassword(d.pop("Epassword", UNSET))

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

        def _parse_card_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        card_nbr = _parse_card_nbr(d.pop("CardNbr", UNSET))

        def _parse_shp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shp_id = _parse_shp_id(d.pop("ShpId", UNSET))

        def _parse_pt_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_tax_id = _parse_pt_tax_id(d.pop("PtTaxId", UNSET))

        def _parse_sv_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sv_tax_id = _parse_sv_tax_id(d.pop("SvTaxId", UNSET))

        def _parse_vh_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vh_tax_id = _parse_vh_tax_id(d.pop("VhTaxId", UNSET))

        def _parse_emp_id_spn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_spn = _parse_emp_id_spn(d.pop("EmpIdSpn", UNSET))

        def _parse_ssn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssn = _parse_ssn(d.pop("Ssn", UNSET))

        def _parse_ssn_spouse(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssn_spouse = _parse_ssn_spouse(d.pop("SsnSpouse", UNSET))

        _date_birth = d.pop("DateBirth", UNSET)
        date_birth: datetime.datetime | Unset
        if isinstance(_date_birth, Unset):
            date_birth = UNSET
        else:
            date_birth = isoparse(_date_birth)

        _date_birth_spouse = d.pop("DateBirthSpouse", UNSET)
        date_birth_spouse: datetime.datetime | Unset
        if isinstance(_date_birth_spouse, Unset):
            date_birth_spouse = UNSET
        else:
            date_birth_spouse = isoparse(_date_birth_spouse)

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

        def _parse_pt_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_sls_typ_id = _parse_pt_sls_typ_id(d.pop("PtSlsTypId", UNSET))

        def _parse_sv_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sv_sls_typ_id = _parse_sv_sls_typ_id(d.pop("SvSlsTypId", UNSET))

        def _parse_vh_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vh_sls_typ_id = _parse_vh_sls_typ_id(d.pop("VhSlsTypId", UNSET))

        def _parse_fl_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fl_sls_typ_id = _parse_fl_sls_typ_id(d.pop("FlSlsTypId", UNSET))

        def _parse_pri_id_oride(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pri_id_oride = _parse_pri_id_oride(d.pop("PriIdOride", UNSET))

        def _parse_pri_id_base(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pri_id_base = _parse_pri_id_base(d.pop("PriIdBase", UNSET))

        allow_special_pri = d.pop("AllowSpecialPri", UNSET)

        pur_reqd = d.pop("PurReqd", UNSET)

        def _parse_pur_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_nbr = _parse_pur_nbr(d.pop("PurNbr", UNSET))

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

        days_payment_avg = d.pop("DaysPaymentAvg", UNSET)

        cutoff_by_cr_limit = d.pop("CutoffByCrLimit", UNSET)

        cutoff_by_aged = d.pop("CutoffByAged", UNSET)

        cutoff_aged_period = d.pop("CutoffAgedPeriod", UNSET)

        amt_cr_limit = d.pop("AmtCrLimit", UNSET)

        amt_cr_limit_invoice = d.pop("AmtCrLimitInvoice", UNSET)

        statement_reqd = d.pop("StatementReqd", UNSET)

        _date_statement = d.pop("DateStatement", UNSET)
        date_statement: datetime.datetime | Unset
        if isinstance(_date_statement, Unset):
            date_statement = UNSET
        else:
            date_statement = isoparse(_date_statement)

        allow_finance_chg = d.pop("AllowFinanceChg", UNSET)

        amt_aged_0 = d.pop("AmtAged0", UNSET)

        amt_aged_1_to_30 = d.pop("AmtAged1to30", UNSET)

        amt_aged_31_to_60 = d.pop("AmtAged31to60", UNSET)

        amt_aged_61_to_90 = d.pop("AmtAged61to90", UNSET)

        amt_aged_over_90 = d.pop("AmtAgedOver90", UNSET)

        amt_bal_open = d.pop("AmtBalOpen", UNSET)

        amt_bal_account = d.pop("AmtBalAccount", UNSET)

        not_id = d.pop("NotId", UNSET)

        company = d.pop("Company", UNSET)

        def _parse_cus_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_1 = _parse_cus_misc_1(d.pop("CusMisc1", UNSET))

        def _parse_cus_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_2 = _parse_cus_misc_2(d.pop("CusMisc2", UNSET))

        def _parse_cus_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_3 = _parse_cus_misc_3(d.pop("CusMisc3", UNSET))

        def _parse_cus_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_4 = _parse_cus_misc_4(d.pop("CusMisc4", UNSET))

        def _parse_cus_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_5 = _parse_cus_misc_5(d.pop("CusMisc5", UNSET))

        def _parse_cus_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_6 = _parse_cus_misc_6(d.pop("CusMisc6", UNSET))

        def _parse_cus_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_7 = _parse_cus_misc_7(d.pop("CusMisc7", UNSET))

        def _parse_cus_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_8 = _parse_cus_misc_8(d.pop("CusMisc8", UNSET))

        def _parse_cus_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_9 = _parse_cus_misc_9(d.pop("CusMisc9", UNSET))

        def _parse_cus_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_10 = _parse_cus_misc_10(d.pop("CusMisc10", UNSET))

        def _parse_cus_misc_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_11 = _parse_cus_misc_11(d.pop("CusMisc11", UNSET))

        def _parse_cus_misc_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_12 = _parse_cus_misc_12(d.pop("CusMisc12", UNSET))

        def _parse_cus_misc_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_13 = _parse_cus_misc_13(d.pop("CusMisc13", UNSET))

        def _parse_cus_misc_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_14 = _parse_cus_misc_14(d.pop("CusMisc14", UNSET))

        def _parse_cus_misc_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_15 = _parse_cus_misc_15(d.pop("CusMisc15", UNSET))

        def _parse_cus_misc_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_16 = _parse_cus_misc_16(d.pop("CusMisc16", UNSET))

        def _parse_cus_misc_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_17 = _parse_cus_misc_17(d.pop("CusMisc17", UNSET))

        def _parse_cus_misc_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_18 = _parse_cus_misc_18(d.pop("CusMisc18", UNSET))

        def _parse_cus_misc_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_19 = _parse_cus_misc_19(d.pop("CusMisc19", UNSET))

        def _parse_cus_misc_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_misc_20 = _parse_cus_misc_20(d.pop("CusMisc20", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cocus = cls(
            id=id,
            name=name,
            name_first=name_first,
            name_middle=name_middle,
            name_last=name_last,
            name_nick=name_nick,
            name_spouse=name_spouse,
            addr_1=addr_1,
            addr_2=addr_2,
            city=city,
            county=county,
            state=state,
            post=post,
            country=country,
            bill_cus_id=bill_cus_id,
            bill_addr_1=bill_addr_1,
            bill_addr_2=bill_addr_2,
            bill_city=bill_city,
            bill_county=bill_county,
            bill_state=bill_state,
            bill_post=bill_post,
            bill_country=bill_country,
            phone_home=phone_home,
            phone_work=phone_work,
            phone_other=phone_other,
            phone_fax=phone_fax,
            contact=contact,
            do_not_call_phone_home=do_not_call_phone_home,
            do_not_call_phone_work=do_not_call_phone_work,
            do_not_call_phone_other=do_not_call_phone_other,
            date_do_not_call=date_do_not_call,
            email_home=email_home,
            email_work=email_work,
            email_other=email_other,
            epassword=epassword,
            typ=typ,
            trm_id=trm_id,
            card_nbr=card_nbr,
            shp_id=shp_id,
            pt_tax_id=pt_tax_id,
            sv_tax_id=sv_tax_id,
            vh_tax_id=vh_tax_id,
            emp_id_spn=emp_id_spn,
            ssn=ssn,
            ssn_spouse=ssn_spouse,
            date_birth=date_birth,
            date_birth_spouse=date_birth_spouse,
            dsb_typ_id=dsb_typ_id,
            mem_typ_id=mem_typ_id,
            rec_typ_id=rec_typ_id,
            pt_sls_typ_id=pt_sls_typ_id,
            sv_sls_typ_id=sv_sls_typ_id,
            vh_sls_typ_id=vh_sls_typ_id,
            fl_sls_typ_id=fl_sls_typ_id,
            pri_id_oride=pri_id_oride,
            pri_id_base=pri_id_base,
            allow_special_pri=allow_special_pri,
            pur_reqd=pur_reqd,
            pur_nbr=pur_nbr,
            core_invoice_reqd=core_invoice_reqd,
            inactive=inactive,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            date_invoice=date_invoice,
            amt_invoice=amt_invoice,
            date_payment=date_payment,
            amt_payment=amt_payment,
            days_payment_avg=days_payment_avg,
            cutoff_by_cr_limit=cutoff_by_cr_limit,
            cutoff_by_aged=cutoff_by_aged,
            cutoff_aged_period=cutoff_aged_period,
            amt_cr_limit=amt_cr_limit,
            amt_cr_limit_invoice=amt_cr_limit_invoice,
            statement_reqd=statement_reqd,
            date_statement=date_statement,
            allow_finance_chg=allow_finance_chg,
            amt_aged_0=amt_aged_0,
            amt_aged_1_to_30=amt_aged_1_to_30,
            amt_aged_31_to_60=amt_aged_31_to_60,
            amt_aged_61_to_90=amt_aged_61_to_90,
            amt_aged_over_90=amt_aged_over_90,
            amt_bal_open=amt_bal_open,
            amt_bal_account=amt_bal_account,
            not_id=not_id,
            company=company,
            cus_misc_1=cus_misc_1,
            cus_misc_2=cus_misc_2,
            cus_misc_3=cus_misc_3,
            cus_misc_4=cus_misc_4,
            cus_misc_5=cus_misc_5,
            cus_misc_6=cus_misc_6,
            cus_misc_7=cus_misc_7,
            cus_misc_8=cus_misc_8,
            cus_misc_9=cus_misc_9,
            cus_misc_10=cus_misc_10,
            cus_misc_11=cus_misc_11,
            cus_misc_12=cus_misc_12,
            cus_misc_13=cus_misc_13,
            cus_misc_14=cus_misc_14,
            cus_misc_15=cus_misc_15,
            cus_misc_16=cus_misc_16,
            cus_misc_17=cus_misc_17,
            cus_misc_18=cus_misc_18,
            cus_misc_19=cus_misc_19,
            cus_misc_20=cus_misc_20,
            ts=ts,
        )

        return cocus

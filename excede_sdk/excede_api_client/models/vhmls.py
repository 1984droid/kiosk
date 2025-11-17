from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHMLS")


@_attrs_define
class VHMLS:
    id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    status: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    cus_addr_1: None | str | Unset = UNSET
    cus_addr_2: None | str | Unset = UNSET
    cus_city: None | str | Unset = UNSET
    cus_county: None | str | Unset = UNSET
    cus_state: None | str | Unset = UNSET
    cus_post: None | str | Unset = UNSET
    cus_phone_1: None | str | Unset = UNSET
    cus_date_birth: datetime.datetime | Unset = UNSET
    cus_pur_nbr: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    bill_cus_id: None | str | Unset = UNSET
    bill_cus_name: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_due: datetime.datetime | Unset = UNSET
    date_deliver: datetime.datetime | Unset = UNSET
    date_invoice: datetime.datetime | None | Unset = UNSET
    emp_id_spn: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    cus_name_cosign: None | str | Unset = UNSET
    cus_addr_1_cosign: None | str | Unset = UNSET
    cus_addr_2_cosign: None | str | Unset = UNSET
    cus_city_cosign: None | str | Unset = UNSET
    cus_county_cosign: None | str | Unset = UNSET
    cus_state_cosign: None | str | Unset = UNSET
    cus_post_cosign: None | str | Unset = UNSET
    cus_phone_1_cosign: None | str | Unset = UNSET
    cus_date_birth_cosign: datetime.datetime | Unset = UNSET
    reg_name: None | str | Unset = UNSET
    reg_addr_1: None | str | Unset = UNSET
    reg_addr_2: None | str | Unset = UNSET
    reg_county: None | str | Unset = UNSET
    reg_city: None | str | Unset = UNSET
    reg_state: None | str | Unset = UNSET
    reg_post: None | str | Unset = UNSET
    ins_agent_name: None | str | Unset = UNSET
    ins_company: None | str | Unset = UNSET
    ins_company_addr_1: None | str | Unset = UNSET
    ins_company_addr_2: None | str | Unset = UNSET
    ins_company_city: None | str | Unset = UNSET
    ins_company_state: None | str | Unset = UNSET
    ins_company_post: None | str | Unset = UNSET
    ins_company_phone_1: None | str | Unset = UNSET
    ins_pol_nbr: None | str | Unset = UNSET
    ins_pol_date_effect: datetime.datetime | Unset = UNSET
    ins_pol_date_expire: datetime.datetime | Unset = UNSET
    amt_ins_pol_comp_ded: float | Unset = UNSET
    amt_ins_pol_coll_ded: float | Unset = UNSET
    count_items: int | Unset = UNSET
    amt_financed: float | Unset = UNSET
    amt_price: float | Unset = UNSET
    amt_excise_tax: float | Unset = UNSET
    amt_unit_property_tax: float | Unset = UNSET
    amt_service_contracts: float | Unset = UNSET
    amt_insurance: float | Unset = UNSET
    amt_fee_registration: float | Unset = UNSET
    amt_fee_doc: float | Unset = UNSET
    amt_fee_smog: float | Unset = UNSET
    amt_fee_inspection: float | Unset = UNSET
    amt_fee_license: float | Unset = UNSET
    amt_fee_title: float | Unset = UNSET
    amt_fee_battery: float | Unset = UNSET
    amt_fee_freight: float | Unset = UNSET
    amt_adds: float | Unset = UNSET
    amt_ipos: float | Unset = UNSET
    amt_incentive: float | Unset = UNSET
    amt_reserve: float | Unset = UNSET
    amt_commission_spn_1: float | Unset = UNSET
    amt_tax_1: float | Unset = UNSET
    amt_tax_2: float | Unset = UNSET
    amt_total_down: float | Unset = UNSET
    amt_cash_down: float | Unset = UNSET
    amt_rebates: float | Unset = UNSET
    amt_trade_equity: float | Unset = UNSET
    amt_trade_actual: float | Unset = UNSET
    amt_trade_allowance: float | Unset = UNSET
    amt_hold_back: float | Unset = UNSET
    amt_lien: float | Unset = UNSET
    amt_over_under_allowance: float | Unset = UNSET
    amt_tire_credit: float | Unset = UNSET
    amt_tire_discount: float | Unset = UNSET
    amt_our_cost: float | Unset = UNSET
    amt_our_cost_estimate: float | Unset = UNSET
    amt_gross_profit: float | Unset = UNSET
    amt_gross_profit_estimate: float | Unset = UNSET
    je_id: int | Unset = UNSET
    posted: int | Unset = UNSET
    invoice_sls_id: None | str | Unset = UNSET
    mls_misc_1: None | str | Unset = UNSET
    mls_misc_2: None | str | Unset = UNSET
    mls_misc_3: None | str | Unset = UNSET
    mls_misc_4: None | str | Unset = UNSET
    mls_misc_5: None | str | Unset = UNSET
    mls_misc_6: None | str | Unset = UNSET
    mls_misc_7: None | str | Unset = UNSET
    mls_misc_8: None | str | Unset = UNSET
    mls_misc_9: None | str | Unset = UNSET
    mls_misc_10: None | str | Unset = UNSET
    mls_misc_11: None | str | Unset = UNSET
    mls_misc_12: None | str | Unset = UNSET
    mls_misc_13: None | str | Unset = UNSET
    mls_misc_14: None | str | Unset = UNSET
    mls_misc_15: None | str | Unset = UNSET
    mls_misc_16: None | str | Unset = UNSET
    mls_misc_17: None | str | Unset = UNSET
    mls_misc_18: None | str | Unset = UNSET
    mls_misc_19: None | str | Unset = UNSET
    mls_misc_20: None | str | Unset = UNSET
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

        status = self.status

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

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

        cus_phone_1: None | str | Unset
        if isinstance(self.cus_phone_1, Unset):
            cus_phone_1 = UNSET
        else:
            cus_phone_1 = self.cus_phone_1

        cus_date_birth: str | Unset = UNSET
        if not isinstance(self.cus_date_birth, Unset):
            cus_date_birth = self.cus_date_birth.isoformat()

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

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        date_due: str | Unset = UNSET
        if not isinstance(self.date_due, Unset):
            date_due = self.date_due.isoformat()

        date_deliver: str | Unset = UNSET
        if not isinstance(self.date_deliver, Unset):
            date_deliver = self.date_deliver.isoformat()

        date_invoice: None | str | Unset
        if isinstance(self.date_invoice, Unset):
            date_invoice = UNSET
        elif isinstance(self.date_invoice, datetime.datetime):
            date_invoice = self.date_invoice.isoformat()
        else:
            date_invoice = self.date_invoice

        emp_id_spn: None | str | Unset
        if isinstance(self.emp_id_spn, Unset):
            emp_id_spn = UNSET
        else:
            emp_id_spn = self.emp_id_spn

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        cus_name_cosign: None | str | Unset
        if isinstance(self.cus_name_cosign, Unset):
            cus_name_cosign = UNSET
        else:
            cus_name_cosign = self.cus_name_cosign

        cus_addr_1_cosign: None | str | Unset
        if isinstance(self.cus_addr_1_cosign, Unset):
            cus_addr_1_cosign = UNSET
        else:
            cus_addr_1_cosign = self.cus_addr_1_cosign

        cus_addr_2_cosign: None | str | Unset
        if isinstance(self.cus_addr_2_cosign, Unset):
            cus_addr_2_cosign = UNSET
        else:
            cus_addr_2_cosign = self.cus_addr_2_cosign

        cus_city_cosign: None | str | Unset
        if isinstance(self.cus_city_cosign, Unset):
            cus_city_cosign = UNSET
        else:
            cus_city_cosign = self.cus_city_cosign

        cus_county_cosign: None | str | Unset
        if isinstance(self.cus_county_cosign, Unset):
            cus_county_cosign = UNSET
        else:
            cus_county_cosign = self.cus_county_cosign

        cus_state_cosign: None | str | Unset
        if isinstance(self.cus_state_cosign, Unset):
            cus_state_cosign = UNSET
        else:
            cus_state_cosign = self.cus_state_cosign

        cus_post_cosign: None | str | Unset
        if isinstance(self.cus_post_cosign, Unset):
            cus_post_cosign = UNSET
        else:
            cus_post_cosign = self.cus_post_cosign

        cus_phone_1_cosign: None | str | Unset
        if isinstance(self.cus_phone_1_cosign, Unset):
            cus_phone_1_cosign = UNSET
        else:
            cus_phone_1_cosign = self.cus_phone_1_cosign

        cus_date_birth_cosign: str | Unset = UNSET
        if not isinstance(self.cus_date_birth_cosign, Unset):
            cus_date_birth_cosign = self.cus_date_birth_cosign.isoformat()

        reg_name: None | str | Unset
        if isinstance(self.reg_name, Unset):
            reg_name = UNSET
        else:
            reg_name = self.reg_name

        reg_addr_1: None | str | Unset
        if isinstance(self.reg_addr_1, Unset):
            reg_addr_1 = UNSET
        else:
            reg_addr_1 = self.reg_addr_1

        reg_addr_2: None | str | Unset
        if isinstance(self.reg_addr_2, Unset):
            reg_addr_2 = UNSET
        else:
            reg_addr_2 = self.reg_addr_2

        reg_county: None | str | Unset
        if isinstance(self.reg_county, Unset):
            reg_county = UNSET
        else:
            reg_county = self.reg_county

        reg_city: None | str | Unset
        if isinstance(self.reg_city, Unset):
            reg_city = UNSET
        else:
            reg_city = self.reg_city

        reg_state: None | str | Unset
        if isinstance(self.reg_state, Unset):
            reg_state = UNSET
        else:
            reg_state = self.reg_state

        reg_post: None | str | Unset
        if isinstance(self.reg_post, Unset):
            reg_post = UNSET
        else:
            reg_post = self.reg_post

        ins_agent_name: None | str | Unset
        if isinstance(self.ins_agent_name, Unset):
            ins_agent_name = UNSET
        else:
            ins_agent_name = self.ins_agent_name

        ins_company: None | str | Unset
        if isinstance(self.ins_company, Unset):
            ins_company = UNSET
        else:
            ins_company = self.ins_company

        ins_company_addr_1: None | str | Unset
        if isinstance(self.ins_company_addr_1, Unset):
            ins_company_addr_1 = UNSET
        else:
            ins_company_addr_1 = self.ins_company_addr_1

        ins_company_addr_2: None | str | Unset
        if isinstance(self.ins_company_addr_2, Unset):
            ins_company_addr_2 = UNSET
        else:
            ins_company_addr_2 = self.ins_company_addr_2

        ins_company_city: None | str | Unset
        if isinstance(self.ins_company_city, Unset):
            ins_company_city = UNSET
        else:
            ins_company_city = self.ins_company_city

        ins_company_state: None | str | Unset
        if isinstance(self.ins_company_state, Unset):
            ins_company_state = UNSET
        else:
            ins_company_state = self.ins_company_state

        ins_company_post: None | str | Unset
        if isinstance(self.ins_company_post, Unset):
            ins_company_post = UNSET
        else:
            ins_company_post = self.ins_company_post

        ins_company_phone_1: None | str | Unset
        if isinstance(self.ins_company_phone_1, Unset):
            ins_company_phone_1 = UNSET
        else:
            ins_company_phone_1 = self.ins_company_phone_1

        ins_pol_nbr: None | str | Unset
        if isinstance(self.ins_pol_nbr, Unset):
            ins_pol_nbr = UNSET
        else:
            ins_pol_nbr = self.ins_pol_nbr

        ins_pol_date_effect: str | Unset = UNSET
        if not isinstance(self.ins_pol_date_effect, Unset):
            ins_pol_date_effect = self.ins_pol_date_effect.isoformat()

        ins_pol_date_expire: str | Unset = UNSET
        if not isinstance(self.ins_pol_date_expire, Unset):
            ins_pol_date_expire = self.ins_pol_date_expire.isoformat()

        amt_ins_pol_comp_ded = self.amt_ins_pol_comp_ded

        amt_ins_pol_coll_ded = self.amt_ins_pol_coll_ded

        count_items = self.count_items

        amt_financed = self.amt_financed

        amt_price = self.amt_price

        amt_excise_tax = self.amt_excise_tax

        amt_unit_property_tax = self.amt_unit_property_tax

        amt_service_contracts = self.amt_service_contracts

        amt_insurance = self.amt_insurance

        amt_fee_registration = self.amt_fee_registration

        amt_fee_doc = self.amt_fee_doc

        amt_fee_smog = self.amt_fee_smog

        amt_fee_inspection = self.amt_fee_inspection

        amt_fee_license = self.amt_fee_license

        amt_fee_title = self.amt_fee_title

        amt_fee_battery = self.amt_fee_battery

        amt_fee_freight = self.amt_fee_freight

        amt_adds = self.amt_adds

        amt_ipos = self.amt_ipos

        amt_incentive = self.amt_incentive

        amt_reserve = self.amt_reserve

        amt_commission_spn_1 = self.amt_commission_spn_1

        amt_tax_1 = self.amt_tax_1

        amt_tax_2 = self.amt_tax_2

        amt_total_down = self.amt_total_down

        amt_cash_down = self.amt_cash_down

        amt_rebates = self.amt_rebates

        amt_trade_equity = self.amt_trade_equity

        amt_trade_actual = self.amt_trade_actual

        amt_trade_allowance = self.amt_trade_allowance

        amt_hold_back = self.amt_hold_back

        amt_lien = self.amt_lien

        amt_over_under_allowance = self.amt_over_under_allowance

        amt_tire_credit = self.amt_tire_credit

        amt_tire_discount = self.amt_tire_discount

        amt_our_cost = self.amt_our_cost

        amt_our_cost_estimate = self.amt_our_cost_estimate

        amt_gross_profit = self.amt_gross_profit

        amt_gross_profit_estimate = self.amt_gross_profit_estimate

        je_id = self.je_id

        posted = self.posted

        invoice_sls_id: None | str | Unset
        if isinstance(self.invoice_sls_id, Unset):
            invoice_sls_id = UNSET
        else:
            invoice_sls_id = self.invoice_sls_id

        mls_misc_1: None | str | Unset
        if isinstance(self.mls_misc_1, Unset):
            mls_misc_1 = UNSET
        else:
            mls_misc_1 = self.mls_misc_1

        mls_misc_2: None | str | Unset
        if isinstance(self.mls_misc_2, Unset):
            mls_misc_2 = UNSET
        else:
            mls_misc_2 = self.mls_misc_2

        mls_misc_3: None | str | Unset
        if isinstance(self.mls_misc_3, Unset):
            mls_misc_3 = UNSET
        else:
            mls_misc_3 = self.mls_misc_3

        mls_misc_4: None | str | Unset
        if isinstance(self.mls_misc_4, Unset):
            mls_misc_4 = UNSET
        else:
            mls_misc_4 = self.mls_misc_4

        mls_misc_5: None | str | Unset
        if isinstance(self.mls_misc_5, Unset):
            mls_misc_5 = UNSET
        else:
            mls_misc_5 = self.mls_misc_5

        mls_misc_6: None | str | Unset
        if isinstance(self.mls_misc_6, Unset):
            mls_misc_6 = UNSET
        else:
            mls_misc_6 = self.mls_misc_6

        mls_misc_7: None | str | Unset
        if isinstance(self.mls_misc_7, Unset):
            mls_misc_7 = UNSET
        else:
            mls_misc_7 = self.mls_misc_7

        mls_misc_8: None | str | Unset
        if isinstance(self.mls_misc_8, Unset):
            mls_misc_8 = UNSET
        else:
            mls_misc_8 = self.mls_misc_8

        mls_misc_9: None | str | Unset
        if isinstance(self.mls_misc_9, Unset):
            mls_misc_9 = UNSET
        else:
            mls_misc_9 = self.mls_misc_9

        mls_misc_10: None | str | Unset
        if isinstance(self.mls_misc_10, Unset):
            mls_misc_10 = UNSET
        else:
            mls_misc_10 = self.mls_misc_10

        mls_misc_11: None | str | Unset
        if isinstance(self.mls_misc_11, Unset):
            mls_misc_11 = UNSET
        else:
            mls_misc_11 = self.mls_misc_11

        mls_misc_12: None | str | Unset
        if isinstance(self.mls_misc_12, Unset):
            mls_misc_12 = UNSET
        else:
            mls_misc_12 = self.mls_misc_12

        mls_misc_13: None | str | Unset
        if isinstance(self.mls_misc_13, Unset):
            mls_misc_13 = UNSET
        else:
            mls_misc_13 = self.mls_misc_13

        mls_misc_14: None | str | Unset
        if isinstance(self.mls_misc_14, Unset):
            mls_misc_14 = UNSET
        else:
            mls_misc_14 = self.mls_misc_14

        mls_misc_15: None | str | Unset
        if isinstance(self.mls_misc_15, Unset):
            mls_misc_15 = UNSET
        else:
            mls_misc_15 = self.mls_misc_15

        mls_misc_16: None | str | Unset
        if isinstance(self.mls_misc_16, Unset):
            mls_misc_16 = UNSET
        else:
            mls_misc_16 = self.mls_misc_16

        mls_misc_17: None | str | Unset
        if isinstance(self.mls_misc_17, Unset):
            mls_misc_17 = UNSET
        else:
            mls_misc_17 = self.mls_misc_17

        mls_misc_18: None | str | Unset
        if isinstance(self.mls_misc_18, Unset):
            mls_misc_18 = UNSET
        else:
            mls_misc_18 = self.mls_misc_18

        mls_misc_19: None | str | Unset
        if isinstance(self.mls_misc_19, Unset):
            mls_misc_19 = UNSET
        else:
            mls_misc_19 = self.mls_misc_19

        mls_misc_20: None | str | Unset
        if isinstance(self.mls_misc_20, Unset):
            mls_misc_20 = UNSET
        else:
            mls_misc_20 = self.mls_misc_20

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
        if status is not UNSET:
            field_dict["Status"] = status
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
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
        if cus_phone_1 is not UNSET:
            field_dict["CusPhone1"] = cus_phone_1
        if cus_date_birth is not UNSET:
            field_dict["CusDateBirth"] = cus_date_birth
        if cus_pur_nbr is not UNSET:
            field_dict["CusPurNbr"] = cus_pur_nbr
        if email is not UNSET:
            field_dict["Email"] = email
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if bill_cus_id is not UNSET:
            field_dict["BillCusId"] = bill_cus_id
        if bill_cus_name is not UNSET:
            field_dict["BillCusName"] = bill_cus_name
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_due is not UNSET:
            field_dict["DateDue"] = date_due
        if date_deliver is not UNSET:
            field_dict["DateDeliver"] = date_deliver
        if date_invoice is not UNSET:
            field_dict["DateInvoice"] = date_invoice
        if emp_id_spn is not UNSET:
            field_dict["EmpIdSpn"] = emp_id_spn
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if cus_name_cosign is not UNSET:
            field_dict["CusNameCosign"] = cus_name_cosign
        if cus_addr_1_cosign is not UNSET:
            field_dict["CusAddr1Cosign"] = cus_addr_1_cosign
        if cus_addr_2_cosign is not UNSET:
            field_dict["CusAddr2Cosign"] = cus_addr_2_cosign
        if cus_city_cosign is not UNSET:
            field_dict["CusCityCosign"] = cus_city_cosign
        if cus_county_cosign is not UNSET:
            field_dict["CusCountyCosign"] = cus_county_cosign
        if cus_state_cosign is not UNSET:
            field_dict["CusStateCosign"] = cus_state_cosign
        if cus_post_cosign is not UNSET:
            field_dict["CusPostCosign"] = cus_post_cosign
        if cus_phone_1_cosign is not UNSET:
            field_dict["CusPhone1Cosign"] = cus_phone_1_cosign
        if cus_date_birth_cosign is not UNSET:
            field_dict["CusDateBirthCosign"] = cus_date_birth_cosign
        if reg_name is not UNSET:
            field_dict["RegName"] = reg_name
        if reg_addr_1 is not UNSET:
            field_dict["RegAddr1"] = reg_addr_1
        if reg_addr_2 is not UNSET:
            field_dict["RegAddr2"] = reg_addr_2
        if reg_county is not UNSET:
            field_dict["RegCounty"] = reg_county
        if reg_city is not UNSET:
            field_dict["RegCity"] = reg_city
        if reg_state is not UNSET:
            field_dict["RegState"] = reg_state
        if reg_post is not UNSET:
            field_dict["RegPost"] = reg_post
        if ins_agent_name is not UNSET:
            field_dict["InsAgentName"] = ins_agent_name
        if ins_company is not UNSET:
            field_dict["InsCompany"] = ins_company
        if ins_company_addr_1 is not UNSET:
            field_dict["InsCompanyAddr1"] = ins_company_addr_1
        if ins_company_addr_2 is not UNSET:
            field_dict["InsCompanyAddr2"] = ins_company_addr_2
        if ins_company_city is not UNSET:
            field_dict["InsCompanyCity"] = ins_company_city
        if ins_company_state is not UNSET:
            field_dict["InsCompanyState"] = ins_company_state
        if ins_company_post is not UNSET:
            field_dict["InsCompanyPost"] = ins_company_post
        if ins_company_phone_1 is not UNSET:
            field_dict["InsCompanyPhone1"] = ins_company_phone_1
        if ins_pol_nbr is not UNSET:
            field_dict["InsPolNbr"] = ins_pol_nbr
        if ins_pol_date_effect is not UNSET:
            field_dict["InsPolDateEffect"] = ins_pol_date_effect
        if ins_pol_date_expire is not UNSET:
            field_dict["InsPolDateExpire"] = ins_pol_date_expire
        if amt_ins_pol_comp_ded is not UNSET:
            field_dict["AmtInsPolCompDed"] = amt_ins_pol_comp_ded
        if amt_ins_pol_coll_ded is not UNSET:
            field_dict["AmtInsPolCollDed"] = amt_ins_pol_coll_ded
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if amt_financed is not UNSET:
            field_dict["AmtFinanced"] = amt_financed
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if amt_excise_tax is not UNSET:
            field_dict["AmtExciseTax"] = amt_excise_tax
        if amt_unit_property_tax is not UNSET:
            field_dict["AmtUnitPropertyTax"] = amt_unit_property_tax
        if amt_service_contracts is not UNSET:
            field_dict["AmtServiceContracts"] = amt_service_contracts
        if amt_insurance is not UNSET:
            field_dict["AmtInsurance"] = amt_insurance
        if amt_fee_registration is not UNSET:
            field_dict["AmtFeeRegistration"] = amt_fee_registration
        if amt_fee_doc is not UNSET:
            field_dict["AmtFeeDoc"] = amt_fee_doc
        if amt_fee_smog is not UNSET:
            field_dict["AmtFeeSmog"] = amt_fee_smog
        if amt_fee_inspection is not UNSET:
            field_dict["AmtFeeInspection"] = amt_fee_inspection
        if amt_fee_license is not UNSET:
            field_dict["AmtFeeLicense"] = amt_fee_license
        if amt_fee_title is not UNSET:
            field_dict["AmtFeeTitle"] = amt_fee_title
        if amt_fee_battery is not UNSET:
            field_dict["AmtFeeBattery"] = amt_fee_battery
        if amt_fee_freight is not UNSET:
            field_dict["AmtFeeFreight"] = amt_fee_freight
        if amt_adds is not UNSET:
            field_dict["AmtAdds"] = amt_adds
        if amt_ipos is not UNSET:
            field_dict["AmtIpos"] = amt_ipos
        if amt_incentive is not UNSET:
            field_dict["AmtIncentive"] = amt_incentive
        if amt_reserve is not UNSET:
            field_dict["AmtReserve"] = amt_reserve
        if amt_commission_spn_1 is not UNSET:
            field_dict["AmtCommissionSpn1"] = amt_commission_spn_1
        if amt_tax_1 is not UNSET:
            field_dict["AmtTax1"] = amt_tax_1
        if amt_tax_2 is not UNSET:
            field_dict["AmtTax2"] = amt_tax_2
        if amt_total_down is not UNSET:
            field_dict["AmtTotalDown"] = amt_total_down
        if amt_cash_down is not UNSET:
            field_dict["AmtCashDown"] = amt_cash_down
        if amt_rebates is not UNSET:
            field_dict["AmtRebates"] = amt_rebates
        if amt_trade_equity is not UNSET:
            field_dict["AmtTradeEquity"] = amt_trade_equity
        if amt_trade_actual is not UNSET:
            field_dict["AmtTradeActual"] = amt_trade_actual
        if amt_trade_allowance is not UNSET:
            field_dict["AmtTradeAllowance"] = amt_trade_allowance
        if amt_hold_back is not UNSET:
            field_dict["AmtHoldBack"] = amt_hold_back
        if amt_lien is not UNSET:
            field_dict["AmtLien"] = amt_lien
        if amt_over_under_allowance is not UNSET:
            field_dict["AmtOverUnderAllowance"] = amt_over_under_allowance
        if amt_tire_credit is not UNSET:
            field_dict["AmtTireCredit"] = amt_tire_credit
        if amt_tire_discount is not UNSET:
            field_dict["AmtTireDiscount"] = amt_tire_discount
        if amt_our_cost is not UNSET:
            field_dict["AmtOurCost"] = amt_our_cost
        if amt_our_cost_estimate is not UNSET:
            field_dict["AmtOurCostEstimate"] = amt_our_cost_estimate
        if amt_gross_profit is not UNSET:
            field_dict["AmtGrossProfit"] = amt_gross_profit
        if amt_gross_profit_estimate is not UNSET:
            field_dict["AmtGrossProfitEstimate"] = amt_gross_profit_estimate
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if invoice_sls_id is not UNSET:
            field_dict["InvoiceSlsId"] = invoice_sls_id
        if mls_misc_1 is not UNSET:
            field_dict["MlsMisc1"] = mls_misc_1
        if mls_misc_2 is not UNSET:
            field_dict["MlsMisc2"] = mls_misc_2
        if mls_misc_3 is not UNSET:
            field_dict["MlsMisc3"] = mls_misc_3
        if mls_misc_4 is not UNSET:
            field_dict["MlsMisc4"] = mls_misc_4
        if mls_misc_5 is not UNSET:
            field_dict["MlsMisc5"] = mls_misc_5
        if mls_misc_6 is not UNSET:
            field_dict["MlsMisc6"] = mls_misc_6
        if mls_misc_7 is not UNSET:
            field_dict["MlsMisc7"] = mls_misc_7
        if mls_misc_8 is not UNSET:
            field_dict["MlsMisc8"] = mls_misc_8
        if mls_misc_9 is not UNSET:
            field_dict["MlsMisc9"] = mls_misc_9
        if mls_misc_10 is not UNSET:
            field_dict["MlsMisc10"] = mls_misc_10
        if mls_misc_11 is not UNSET:
            field_dict["MlsMisc11"] = mls_misc_11
        if mls_misc_12 is not UNSET:
            field_dict["MlsMisc12"] = mls_misc_12
        if mls_misc_13 is not UNSET:
            field_dict["MlsMisc13"] = mls_misc_13
        if mls_misc_14 is not UNSET:
            field_dict["MlsMisc14"] = mls_misc_14
        if mls_misc_15 is not UNSET:
            field_dict["MlsMisc15"] = mls_misc_15
        if mls_misc_16 is not UNSET:
            field_dict["MlsMisc16"] = mls_misc_16
        if mls_misc_17 is not UNSET:
            field_dict["MlsMisc17"] = mls_misc_17
        if mls_misc_18 is not UNSET:
            field_dict["MlsMisc18"] = mls_misc_18
        if mls_misc_19 is not UNSET:
            field_dict["MlsMisc19"] = mls_misc_19
        if mls_misc_20 is not UNSET:
            field_dict["MlsMisc20"] = mls_misc_20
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

        status = d.pop("Status", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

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

        def _parse_cus_phone_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_phone_1 = _parse_cus_phone_1(d.pop("CusPhone1", UNSET))

        _cus_date_birth = d.pop("CusDateBirth", UNSET)
        cus_date_birth: datetime.datetime | Unset
        if isinstance(_cus_date_birth, Unset):
            cus_date_birth = UNSET
        else:
            cus_date_birth = isoparse(_cus_date_birth)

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

        _date_due = d.pop("DateDue", UNSET)
        date_due: datetime.datetime | Unset
        if isinstance(_date_due, Unset):
            date_due = UNSET
        else:
            date_due = isoparse(_date_due)

        _date_deliver = d.pop("DateDeliver", UNSET)
        date_deliver: datetime.datetime | Unset
        if isinstance(_date_deliver, Unset):
            date_deliver = UNSET
        else:
            date_deliver = isoparse(_date_deliver)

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

        def _parse_emp_id_spn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_spn = _parse_emp_id_spn(d.pop("EmpIdSpn", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_cus_name_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name_cosign = _parse_cus_name_cosign(d.pop("CusNameCosign", UNSET))

        def _parse_cus_addr_1_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_addr_1_cosign = _parse_cus_addr_1_cosign(d.pop("CusAddr1Cosign", UNSET))

        def _parse_cus_addr_2_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_addr_2_cosign = _parse_cus_addr_2_cosign(d.pop("CusAddr2Cosign", UNSET))

        def _parse_cus_city_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_city_cosign = _parse_cus_city_cosign(d.pop("CusCityCosign", UNSET))

        def _parse_cus_county_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_county_cosign = _parse_cus_county_cosign(d.pop("CusCountyCosign", UNSET))

        def _parse_cus_state_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_state_cosign = _parse_cus_state_cosign(d.pop("CusStateCosign", UNSET))

        def _parse_cus_post_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_post_cosign = _parse_cus_post_cosign(d.pop("CusPostCosign", UNSET))

        def _parse_cus_phone_1_cosign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_phone_1_cosign = _parse_cus_phone_1_cosign(d.pop("CusPhone1Cosign", UNSET))

        _cus_date_birth_cosign = d.pop("CusDateBirthCosign", UNSET)
        cus_date_birth_cosign: datetime.datetime | Unset
        if isinstance(_cus_date_birth_cosign, Unset):
            cus_date_birth_cosign = UNSET
        else:
            cus_date_birth_cosign = isoparse(_cus_date_birth_cosign)

        def _parse_reg_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reg_name = _parse_reg_name(d.pop("RegName", UNSET))

        def _parse_reg_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reg_addr_1 = _parse_reg_addr_1(d.pop("RegAddr1", UNSET))

        def _parse_reg_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reg_addr_2 = _parse_reg_addr_2(d.pop("RegAddr2", UNSET))

        def _parse_reg_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reg_county = _parse_reg_county(d.pop("RegCounty", UNSET))

        def _parse_reg_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reg_city = _parse_reg_city(d.pop("RegCity", UNSET))

        def _parse_reg_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reg_state = _parse_reg_state(d.pop("RegState", UNSET))

        def _parse_reg_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reg_post = _parse_reg_post(d.pop("RegPost", UNSET))

        def _parse_ins_agent_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_agent_name = _parse_ins_agent_name(d.pop("InsAgentName", UNSET))

        def _parse_ins_company(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_company = _parse_ins_company(d.pop("InsCompany", UNSET))

        def _parse_ins_company_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_company_addr_1 = _parse_ins_company_addr_1(d.pop("InsCompanyAddr1", UNSET))

        def _parse_ins_company_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_company_addr_2 = _parse_ins_company_addr_2(d.pop("InsCompanyAddr2", UNSET))

        def _parse_ins_company_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_company_city = _parse_ins_company_city(d.pop("InsCompanyCity", UNSET))

        def _parse_ins_company_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_company_state = _parse_ins_company_state(d.pop("InsCompanyState", UNSET))

        def _parse_ins_company_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_company_post = _parse_ins_company_post(d.pop("InsCompanyPost", UNSET))

        def _parse_ins_company_phone_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_company_phone_1 = _parse_ins_company_phone_1(d.pop("InsCompanyPhone1", UNSET))

        def _parse_ins_pol_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ins_pol_nbr = _parse_ins_pol_nbr(d.pop("InsPolNbr", UNSET))

        _ins_pol_date_effect = d.pop("InsPolDateEffect", UNSET)
        ins_pol_date_effect: datetime.datetime | Unset
        if isinstance(_ins_pol_date_effect, Unset):
            ins_pol_date_effect = UNSET
        else:
            ins_pol_date_effect = isoparse(_ins_pol_date_effect)

        _ins_pol_date_expire = d.pop("InsPolDateExpire", UNSET)
        ins_pol_date_expire: datetime.datetime | Unset
        if isinstance(_ins_pol_date_expire, Unset):
            ins_pol_date_expire = UNSET
        else:
            ins_pol_date_expire = isoparse(_ins_pol_date_expire)

        amt_ins_pol_comp_ded = d.pop("AmtInsPolCompDed", UNSET)

        amt_ins_pol_coll_ded = d.pop("AmtInsPolCollDed", UNSET)

        count_items = d.pop("CountItems", UNSET)

        amt_financed = d.pop("AmtFinanced", UNSET)

        amt_price = d.pop("AmtPrice", UNSET)

        amt_excise_tax = d.pop("AmtExciseTax", UNSET)

        amt_unit_property_tax = d.pop("AmtUnitPropertyTax", UNSET)

        amt_service_contracts = d.pop("AmtServiceContracts", UNSET)

        amt_insurance = d.pop("AmtInsurance", UNSET)

        amt_fee_registration = d.pop("AmtFeeRegistration", UNSET)

        amt_fee_doc = d.pop("AmtFeeDoc", UNSET)

        amt_fee_smog = d.pop("AmtFeeSmog", UNSET)

        amt_fee_inspection = d.pop("AmtFeeInspection", UNSET)

        amt_fee_license = d.pop("AmtFeeLicense", UNSET)

        amt_fee_title = d.pop("AmtFeeTitle", UNSET)

        amt_fee_battery = d.pop("AmtFeeBattery", UNSET)

        amt_fee_freight = d.pop("AmtFeeFreight", UNSET)

        amt_adds = d.pop("AmtAdds", UNSET)

        amt_ipos = d.pop("AmtIpos", UNSET)

        amt_incentive = d.pop("AmtIncentive", UNSET)

        amt_reserve = d.pop("AmtReserve", UNSET)

        amt_commission_spn_1 = d.pop("AmtCommissionSpn1", UNSET)

        amt_tax_1 = d.pop("AmtTax1", UNSET)

        amt_tax_2 = d.pop("AmtTax2", UNSET)

        amt_total_down = d.pop("AmtTotalDown", UNSET)

        amt_cash_down = d.pop("AmtCashDown", UNSET)

        amt_rebates = d.pop("AmtRebates", UNSET)

        amt_trade_equity = d.pop("AmtTradeEquity", UNSET)

        amt_trade_actual = d.pop("AmtTradeActual", UNSET)

        amt_trade_allowance = d.pop("AmtTradeAllowance", UNSET)

        amt_hold_back = d.pop("AmtHoldBack", UNSET)

        amt_lien = d.pop("AmtLien", UNSET)

        amt_over_under_allowance = d.pop("AmtOverUnderAllowance", UNSET)

        amt_tire_credit = d.pop("AmtTireCredit", UNSET)

        amt_tire_discount = d.pop("AmtTireDiscount", UNSET)

        amt_our_cost = d.pop("AmtOurCost", UNSET)

        amt_our_cost_estimate = d.pop("AmtOurCostEstimate", UNSET)

        amt_gross_profit = d.pop("AmtGrossProfit", UNSET)

        amt_gross_profit_estimate = d.pop("AmtGrossProfitEstimate", UNSET)

        je_id = d.pop("JeId", UNSET)

        posted = d.pop("Posted", UNSET)

        def _parse_invoice_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_sls_id = _parse_invoice_sls_id(d.pop("InvoiceSlsId", UNSET))

        def _parse_mls_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_1 = _parse_mls_misc_1(d.pop("MlsMisc1", UNSET))

        def _parse_mls_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_2 = _parse_mls_misc_2(d.pop("MlsMisc2", UNSET))

        def _parse_mls_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_3 = _parse_mls_misc_3(d.pop("MlsMisc3", UNSET))

        def _parse_mls_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_4 = _parse_mls_misc_4(d.pop("MlsMisc4", UNSET))

        def _parse_mls_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_5 = _parse_mls_misc_5(d.pop("MlsMisc5", UNSET))

        def _parse_mls_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_6 = _parse_mls_misc_6(d.pop("MlsMisc6", UNSET))

        def _parse_mls_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_7 = _parse_mls_misc_7(d.pop("MlsMisc7", UNSET))

        def _parse_mls_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_8 = _parse_mls_misc_8(d.pop("MlsMisc8", UNSET))

        def _parse_mls_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_9 = _parse_mls_misc_9(d.pop("MlsMisc9", UNSET))

        def _parse_mls_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_10 = _parse_mls_misc_10(d.pop("MlsMisc10", UNSET))

        def _parse_mls_misc_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_11 = _parse_mls_misc_11(d.pop("MlsMisc11", UNSET))

        def _parse_mls_misc_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_12 = _parse_mls_misc_12(d.pop("MlsMisc12", UNSET))

        def _parse_mls_misc_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_13 = _parse_mls_misc_13(d.pop("MlsMisc13", UNSET))

        def _parse_mls_misc_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_14 = _parse_mls_misc_14(d.pop("MlsMisc14", UNSET))

        def _parse_mls_misc_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_15 = _parse_mls_misc_15(d.pop("MlsMisc15", UNSET))

        def _parse_mls_misc_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_16 = _parse_mls_misc_16(d.pop("MlsMisc16", UNSET))

        def _parse_mls_misc_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_17 = _parse_mls_misc_17(d.pop("MlsMisc17", UNSET))

        def _parse_mls_misc_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_18 = _parse_mls_misc_18(d.pop("MlsMisc18", UNSET))

        def _parse_mls_misc_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_19 = _parse_mls_misc_19(d.pop("MlsMisc19", UNSET))

        def _parse_mls_misc_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_misc_20 = _parse_mls_misc_20(d.pop("MlsMisc20", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhmls = cls(
            id=id,
            sls_typ_id=sls_typ_id,
            status=status,
            brn_id=brn_id,
            cus_id=cus_id,
            cus_name=cus_name,
            cus_addr_1=cus_addr_1,
            cus_addr_2=cus_addr_2,
            cus_city=cus_city,
            cus_county=cus_county,
            cus_state=cus_state,
            cus_post=cus_post,
            cus_phone_1=cus_phone_1,
            cus_date_birth=cus_date_birth,
            cus_pur_nbr=cus_pur_nbr,
            email=email,
            tax_id=tax_id,
            bill_cus_id=bill_cus_id,
            bill_cus_name=bill_cus_name,
            trm_id=trm_id,
            date_create=date_create,
            date_update=date_update,
            date_due=date_due,
            date_deliver=date_deliver,
            date_invoice=date_invoice,
            emp_id_spn=emp_id_spn,
            emp_id=emp_id,
            cus_name_cosign=cus_name_cosign,
            cus_addr_1_cosign=cus_addr_1_cosign,
            cus_addr_2_cosign=cus_addr_2_cosign,
            cus_city_cosign=cus_city_cosign,
            cus_county_cosign=cus_county_cosign,
            cus_state_cosign=cus_state_cosign,
            cus_post_cosign=cus_post_cosign,
            cus_phone_1_cosign=cus_phone_1_cosign,
            cus_date_birth_cosign=cus_date_birth_cosign,
            reg_name=reg_name,
            reg_addr_1=reg_addr_1,
            reg_addr_2=reg_addr_2,
            reg_county=reg_county,
            reg_city=reg_city,
            reg_state=reg_state,
            reg_post=reg_post,
            ins_agent_name=ins_agent_name,
            ins_company=ins_company,
            ins_company_addr_1=ins_company_addr_1,
            ins_company_addr_2=ins_company_addr_2,
            ins_company_city=ins_company_city,
            ins_company_state=ins_company_state,
            ins_company_post=ins_company_post,
            ins_company_phone_1=ins_company_phone_1,
            ins_pol_nbr=ins_pol_nbr,
            ins_pol_date_effect=ins_pol_date_effect,
            ins_pol_date_expire=ins_pol_date_expire,
            amt_ins_pol_comp_ded=amt_ins_pol_comp_ded,
            amt_ins_pol_coll_ded=amt_ins_pol_coll_ded,
            count_items=count_items,
            amt_financed=amt_financed,
            amt_price=amt_price,
            amt_excise_tax=amt_excise_tax,
            amt_unit_property_tax=amt_unit_property_tax,
            amt_service_contracts=amt_service_contracts,
            amt_insurance=amt_insurance,
            amt_fee_registration=amt_fee_registration,
            amt_fee_doc=amt_fee_doc,
            amt_fee_smog=amt_fee_smog,
            amt_fee_inspection=amt_fee_inspection,
            amt_fee_license=amt_fee_license,
            amt_fee_title=amt_fee_title,
            amt_fee_battery=amt_fee_battery,
            amt_fee_freight=amt_fee_freight,
            amt_adds=amt_adds,
            amt_ipos=amt_ipos,
            amt_incentive=amt_incentive,
            amt_reserve=amt_reserve,
            amt_commission_spn_1=amt_commission_spn_1,
            amt_tax_1=amt_tax_1,
            amt_tax_2=amt_tax_2,
            amt_total_down=amt_total_down,
            amt_cash_down=amt_cash_down,
            amt_rebates=amt_rebates,
            amt_trade_equity=amt_trade_equity,
            amt_trade_actual=amt_trade_actual,
            amt_trade_allowance=amt_trade_allowance,
            amt_hold_back=amt_hold_back,
            amt_lien=amt_lien,
            amt_over_under_allowance=amt_over_under_allowance,
            amt_tire_credit=amt_tire_credit,
            amt_tire_discount=amt_tire_discount,
            amt_our_cost=amt_our_cost,
            amt_our_cost_estimate=amt_our_cost_estimate,
            amt_gross_profit=amt_gross_profit,
            amt_gross_profit_estimate=amt_gross_profit_estimate,
            je_id=je_id,
            posted=posted,
            invoice_sls_id=invoice_sls_id,
            mls_misc_1=mls_misc_1,
            mls_misc_2=mls_misc_2,
            mls_misc_3=mls_misc_3,
            mls_misc_4=mls_misc_4,
            mls_misc_5=mls_misc_5,
            mls_misc_6=mls_misc_6,
            mls_misc_7=mls_misc_7,
            mls_misc_8=mls_misc_8,
            mls_misc_9=mls_misc_9,
            mls_misc_10=mls_misc_10,
            mls_misc_11=mls_misc_11,
            mls_misc_12=mls_misc_12,
            mls_misc_13=mls_misc_13,
            mls_misc_14=mls_misc_14,
            mls_misc_15=mls_misc_15,
            mls_misc_16=mls_misc_16,
            mls_misc_17=mls_misc_17,
            mls_misc_18=mls_misc_18,
            mls_misc_19=mls_misc_19,
            mls_misc_20=mls_misc_20,
            ts=ts,
        )

        return vhmls

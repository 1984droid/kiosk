from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHMLSVIN")


@_attrs_define
class VHMLSVIN:
    sls_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    ship_addr_1: None | str | Unset = UNSET
    ship_addr_2: None | str | Unset = UNSET
    ship_city: None | str | Unset = UNSET
    ship_county: None | str | Unset = UNSET
    ship_state: None | str | Unset = UNSET
    ship_post: None | str | Unset = UNSET
    ship_phone_1: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    skip: int | Unset = UNSET
    count_items: int | Unset = UNSET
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
    amt_hold_back: float | Unset = UNSET
    amt_over_under_allowance: float | Unset = UNSET
    amt_tire_credit: float | Unset = UNSET
    amt_tire_discount: float | Unset = UNSET
    amt_our_cost: float | Unset = UNSET
    amt_our_cost_estimate: float | Unset = UNSET
    amt_lien: float | Unset = UNSET
    lien_ven_id: None | str | Unset = UNSET
    lien_ven_name: None | str | Unset = UNSET
    lien_payoff_date_expire: datetime.datetime | Unset = UNSET
    lien_payoff_verifier: None | str | Unset = UNSET
    lien_payoff_acct_nbr: None | str | Unset = UNSET
    lien_payoff_name: None | str | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    excise_tax_auto: int | Unset = UNSET
    unit_property_tax_auto: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    condition: int | Unset = UNSET
    typ_id: None | str | Unset = UNSET
    unt_id_over_under: None | str | Unset = UNSET
    mls_vin_misc_1: None | str | Unset = UNSET
    mls_vin_misc_2: None | str | Unset = UNSET
    mls_vin_misc_3: None | str | Unset = UNSET
    mls_vin_misc_4: None | str | Unset = UNSET
    mls_vin_misc_5: None | str | Unset = UNSET
    mls_vin_misc_6: None | str | Unset = UNSET
    mls_vin_misc_7: None | str | Unset = UNSET
    mls_vin_misc_8: None | str | Unset = UNSET
    mls_vin_misc_9: None | str | Unset = UNSET
    mls_vin_misc_10: None | str | Unset = UNSET
    mls_vin_misc_11: None | str | Unset = UNSET
    mls_vin_misc_12: None | str | Unset = UNSET
    mls_vin_misc_13: None | str | Unset = UNSET
    mls_vin_misc_14: None | str | Unset = UNSET
    mls_vin_misc_15: None | str | Unset = UNSET
    mls_vin_misc_16: None | str | Unset = UNSET
    mls_vin_misc_17: None | str | Unset = UNSET
    mls_vin_misc_18: None | str | Unset = UNSET
    mls_vin_misc_19: None | str | Unset = UNSET
    mls_vin_misc_20: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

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

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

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

        itm_typ = self.itm_typ

        skip = self.skip

        count_items = self.count_items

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

        amt_hold_back = self.amt_hold_back

        amt_over_under_allowance = self.amt_over_under_allowance

        amt_tire_credit = self.amt_tire_credit

        amt_tire_discount = self.amt_tire_discount

        amt_our_cost = self.amt_our_cost

        amt_our_cost_estimate = self.amt_our_cost_estimate

        amt_lien = self.amt_lien

        lien_ven_id: None | str | Unset
        if isinstance(self.lien_ven_id, Unset):
            lien_ven_id = UNSET
        else:
            lien_ven_id = self.lien_ven_id

        lien_ven_name: None | str | Unset
        if isinstance(self.lien_ven_name, Unset):
            lien_ven_name = UNSET
        else:
            lien_ven_name = self.lien_ven_name

        lien_payoff_date_expire: str | Unset = UNSET
        if not isinstance(self.lien_payoff_date_expire, Unset):
            lien_payoff_date_expire = self.lien_payoff_date_expire.isoformat()

        lien_payoff_verifier: None | str | Unset
        if isinstance(self.lien_payoff_verifier, Unset):
            lien_payoff_verifier = UNSET
        else:
            lien_payoff_verifier = self.lien_payoff_verifier

        lien_payoff_acct_nbr: None | str | Unset
        if isinstance(self.lien_payoff_acct_nbr, Unset):
            lien_payoff_acct_nbr = UNSET
        else:
            lien_payoff_acct_nbr = self.lien_payoff_acct_nbr

        lien_payoff_name: None | str | Unset
        if isinstance(self.lien_payoff_name, Unset):
            lien_payoff_name = UNSET
        else:
            lien_payoff_name = self.lien_payoff_name

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        excise_tax_auto = self.excise_tax_auto

        unit_property_tax_auto = self.unit_property_tax_auto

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

        condition = self.condition

        typ_id: None | str | Unset
        if isinstance(self.typ_id, Unset):
            typ_id = UNSET
        else:
            typ_id = self.typ_id

        unt_id_over_under: None | str | Unset
        if isinstance(self.unt_id_over_under, Unset):
            unt_id_over_under = UNSET
        else:
            unt_id_over_under = self.unt_id_over_under

        mls_vin_misc_1: None | str | Unset
        if isinstance(self.mls_vin_misc_1, Unset):
            mls_vin_misc_1 = UNSET
        else:
            mls_vin_misc_1 = self.mls_vin_misc_1

        mls_vin_misc_2: None | str | Unset
        if isinstance(self.mls_vin_misc_2, Unset):
            mls_vin_misc_2 = UNSET
        else:
            mls_vin_misc_2 = self.mls_vin_misc_2

        mls_vin_misc_3: None | str | Unset
        if isinstance(self.mls_vin_misc_3, Unset):
            mls_vin_misc_3 = UNSET
        else:
            mls_vin_misc_3 = self.mls_vin_misc_3

        mls_vin_misc_4: None | str | Unset
        if isinstance(self.mls_vin_misc_4, Unset):
            mls_vin_misc_4 = UNSET
        else:
            mls_vin_misc_4 = self.mls_vin_misc_4

        mls_vin_misc_5: None | str | Unset
        if isinstance(self.mls_vin_misc_5, Unset):
            mls_vin_misc_5 = UNSET
        else:
            mls_vin_misc_5 = self.mls_vin_misc_5

        mls_vin_misc_6: None | str | Unset
        if isinstance(self.mls_vin_misc_6, Unset):
            mls_vin_misc_6 = UNSET
        else:
            mls_vin_misc_6 = self.mls_vin_misc_6

        mls_vin_misc_7: None | str | Unset
        if isinstance(self.mls_vin_misc_7, Unset):
            mls_vin_misc_7 = UNSET
        else:
            mls_vin_misc_7 = self.mls_vin_misc_7

        mls_vin_misc_8: None | str | Unset
        if isinstance(self.mls_vin_misc_8, Unset):
            mls_vin_misc_8 = UNSET
        else:
            mls_vin_misc_8 = self.mls_vin_misc_8

        mls_vin_misc_9: None | str | Unset
        if isinstance(self.mls_vin_misc_9, Unset):
            mls_vin_misc_9 = UNSET
        else:
            mls_vin_misc_9 = self.mls_vin_misc_9

        mls_vin_misc_10: None | str | Unset
        if isinstance(self.mls_vin_misc_10, Unset):
            mls_vin_misc_10 = UNSET
        else:
            mls_vin_misc_10 = self.mls_vin_misc_10

        mls_vin_misc_11: None | str | Unset
        if isinstance(self.mls_vin_misc_11, Unset):
            mls_vin_misc_11 = UNSET
        else:
            mls_vin_misc_11 = self.mls_vin_misc_11

        mls_vin_misc_12: None | str | Unset
        if isinstance(self.mls_vin_misc_12, Unset):
            mls_vin_misc_12 = UNSET
        else:
            mls_vin_misc_12 = self.mls_vin_misc_12

        mls_vin_misc_13: None | str | Unset
        if isinstance(self.mls_vin_misc_13, Unset):
            mls_vin_misc_13 = UNSET
        else:
            mls_vin_misc_13 = self.mls_vin_misc_13

        mls_vin_misc_14: None | str | Unset
        if isinstance(self.mls_vin_misc_14, Unset):
            mls_vin_misc_14 = UNSET
        else:
            mls_vin_misc_14 = self.mls_vin_misc_14

        mls_vin_misc_15: None | str | Unset
        if isinstance(self.mls_vin_misc_15, Unset):
            mls_vin_misc_15 = UNSET
        else:
            mls_vin_misc_15 = self.mls_vin_misc_15

        mls_vin_misc_16: None | str | Unset
        if isinstance(self.mls_vin_misc_16, Unset):
            mls_vin_misc_16 = UNSET
        else:
            mls_vin_misc_16 = self.mls_vin_misc_16

        mls_vin_misc_17: None | str | Unset
        if isinstance(self.mls_vin_misc_17, Unset):
            mls_vin_misc_17 = UNSET
        else:
            mls_vin_misc_17 = self.mls_vin_misc_17

        mls_vin_misc_18: None | str | Unset
        if isinstance(self.mls_vin_misc_18, Unset):
            mls_vin_misc_18 = UNSET
        else:
            mls_vin_misc_18 = self.mls_vin_misc_18

        mls_vin_misc_19: None | str | Unset
        if isinstance(self.mls_vin_misc_19, Unset):
            mls_vin_misc_19 = UNSET
        else:
            mls_vin_misc_19 = self.mls_vin_misc_19

        mls_vin_misc_20: None | str | Unset
        if isinstance(self.mls_vin_misc_20, Unset):
            mls_vin_misc_20 = UNSET
        else:
            mls_vin_misc_20 = self.mls_vin_misc_20

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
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
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if skip is not UNSET:
            field_dict["Skip"] = skip
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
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
        if amt_hold_back is not UNSET:
            field_dict["AmtHoldBack"] = amt_hold_back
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
        if amt_lien is not UNSET:
            field_dict["AmtLien"] = amt_lien
        if lien_ven_id is not UNSET:
            field_dict["LienVenId"] = lien_ven_id
        if lien_ven_name is not UNSET:
            field_dict["LienVenName"] = lien_ven_name
        if lien_payoff_date_expire is not UNSET:
            field_dict["LienPayoffDateExpire"] = lien_payoff_date_expire
        if lien_payoff_verifier is not UNSET:
            field_dict["LienPayoffVerifier"] = lien_payoff_verifier
        if lien_payoff_acct_nbr is not UNSET:
            field_dict["LienPayoffAcctNbr"] = lien_payoff_acct_nbr
        if lien_payoff_name is not UNSET:
            field_dict["LienPayoffName"] = lien_payoff_name
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if excise_tax_auto is not UNSET:
            field_dict["ExciseTaxAuto"] = excise_tax_auto
        if unit_property_tax_auto is not UNSET:
            field_dict["UnitPropertyTaxAuto"] = unit_property_tax_auto
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if condition is not UNSET:
            field_dict["Condition"] = condition
        if typ_id is not UNSET:
            field_dict["TypId"] = typ_id
        if unt_id_over_under is not UNSET:
            field_dict["UntIdOverUnder"] = unt_id_over_under
        if mls_vin_misc_1 is not UNSET:
            field_dict["MlsVinMisc1"] = mls_vin_misc_1
        if mls_vin_misc_2 is not UNSET:
            field_dict["MlsVinMisc2"] = mls_vin_misc_2
        if mls_vin_misc_3 is not UNSET:
            field_dict["MlsVinMisc3"] = mls_vin_misc_3
        if mls_vin_misc_4 is not UNSET:
            field_dict["MlsVinMisc4"] = mls_vin_misc_4
        if mls_vin_misc_5 is not UNSET:
            field_dict["MlsVinMisc5"] = mls_vin_misc_5
        if mls_vin_misc_6 is not UNSET:
            field_dict["MlsVinMisc6"] = mls_vin_misc_6
        if mls_vin_misc_7 is not UNSET:
            field_dict["MlsVinMisc7"] = mls_vin_misc_7
        if mls_vin_misc_8 is not UNSET:
            field_dict["MlsVinMisc8"] = mls_vin_misc_8
        if mls_vin_misc_9 is not UNSET:
            field_dict["MlsVinMisc9"] = mls_vin_misc_9
        if mls_vin_misc_10 is not UNSET:
            field_dict["MlsVinMisc10"] = mls_vin_misc_10
        if mls_vin_misc_11 is not UNSET:
            field_dict["MlsVinMisc11"] = mls_vin_misc_11
        if mls_vin_misc_12 is not UNSET:
            field_dict["MlsVinMisc12"] = mls_vin_misc_12
        if mls_vin_misc_13 is not UNSET:
            field_dict["MlsVinMisc13"] = mls_vin_misc_13
        if mls_vin_misc_14 is not UNSET:
            field_dict["MlsVinMisc14"] = mls_vin_misc_14
        if mls_vin_misc_15 is not UNSET:
            field_dict["MlsVinMisc15"] = mls_vin_misc_15
        if mls_vin_misc_16 is not UNSET:
            field_dict["MlsVinMisc16"] = mls_vin_misc_16
        if mls_vin_misc_17 is not UNSET:
            field_dict["MlsVinMisc17"] = mls_vin_misc_17
        if mls_vin_misc_18 is not UNSET:
            field_dict["MlsVinMisc18"] = mls_vin_misc_18
        if mls_vin_misc_19 is not UNSET:
            field_dict["MlsVinMisc19"] = mls_vin_misc_19
        if mls_vin_misc_20 is not UNSET:
            field_dict["MlsVinMisc20"] = mls_vin_misc_20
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

        itm_typ = d.pop("ItmTyp", UNSET)

        skip = d.pop("Skip", UNSET)

        count_items = d.pop("CountItems", UNSET)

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

        amt_hold_back = d.pop("AmtHoldBack", UNSET)

        amt_over_under_allowance = d.pop("AmtOverUnderAllowance", UNSET)

        amt_tire_credit = d.pop("AmtTireCredit", UNSET)

        amt_tire_discount = d.pop("AmtTireDiscount", UNSET)

        amt_our_cost = d.pop("AmtOurCost", UNSET)

        amt_our_cost_estimate = d.pop("AmtOurCostEstimate", UNSET)

        amt_lien = d.pop("AmtLien", UNSET)

        def _parse_lien_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lien_ven_id = _parse_lien_ven_id(d.pop("LienVenId", UNSET))

        def _parse_lien_ven_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lien_ven_name = _parse_lien_ven_name(d.pop("LienVenName", UNSET))

        _lien_payoff_date_expire = d.pop("LienPayoffDateExpire", UNSET)
        lien_payoff_date_expire: datetime.datetime | Unset
        if isinstance(_lien_payoff_date_expire, Unset):
            lien_payoff_date_expire = UNSET
        else:
            lien_payoff_date_expire = isoparse(_lien_payoff_date_expire)

        def _parse_lien_payoff_verifier(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lien_payoff_verifier = _parse_lien_payoff_verifier(d.pop("LienPayoffVerifier", UNSET))

        def _parse_lien_payoff_acct_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lien_payoff_acct_nbr = _parse_lien_payoff_acct_nbr(d.pop("LienPayoffAcctNbr", UNSET))

        def _parse_lien_payoff_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lien_payoff_name = _parse_lien_payoff_name(d.pop("LienPayoffName", UNSET))

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        excise_tax_auto = d.pop("ExciseTaxAuto", UNSET)

        unit_property_tax_auto = d.pop("UnitPropertyTaxAuto", UNSET)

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

        condition = d.pop("Condition", UNSET)

        def _parse_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ_id = _parse_typ_id(d.pop("TypId", UNSET))

        def _parse_unt_id_over_under(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id_over_under = _parse_unt_id_over_under(d.pop("UntIdOverUnder", UNSET))

        def _parse_mls_vin_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_1 = _parse_mls_vin_misc_1(d.pop("MlsVinMisc1", UNSET))

        def _parse_mls_vin_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_2 = _parse_mls_vin_misc_2(d.pop("MlsVinMisc2", UNSET))

        def _parse_mls_vin_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_3 = _parse_mls_vin_misc_3(d.pop("MlsVinMisc3", UNSET))

        def _parse_mls_vin_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_4 = _parse_mls_vin_misc_4(d.pop("MlsVinMisc4", UNSET))

        def _parse_mls_vin_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_5 = _parse_mls_vin_misc_5(d.pop("MlsVinMisc5", UNSET))

        def _parse_mls_vin_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_6 = _parse_mls_vin_misc_6(d.pop("MlsVinMisc6", UNSET))

        def _parse_mls_vin_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_7 = _parse_mls_vin_misc_7(d.pop("MlsVinMisc7", UNSET))

        def _parse_mls_vin_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_8 = _parse_mls_vin_misc_8(d.pop("MlsVinMisc8", UNSET))

        def _parse_mls_vin_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_9 = _parse_mls_vin_misc_9(d.pop("MlsVinMisc9", UNSET))

        def _parse_mls_vin_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_10 = _parse_mls_vin_misc_10(d.pop("MlsVinMisc10", UNSET))

        def _parse_mls_vin_misc_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_11 = _parse_mls_vin_misc_11(d.pop("MlsVinMisc11", UNSET))

        def _parse_mls_vin_misc_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_12 = _parse_mls_vin_misc_12(d.pop("MlsVinMisc12", UNSET))

        def _parse_mls_vin_misc_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_13 = _parse_mls_vin_misc_13(d.pop("MlsVinMisc13", UNSET))

        def _parse_mls_vin_misc_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_14 = _parse_mls_vin_misc_14(d.pop("MlsVinMisc14", UNSET))

        def _parse_mls_vin_misc_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_15 = _parse_mls_vin_misc_15(d.pop("MlsVinMisc15", UNSET))

        def _parse_mls_vin_misc_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_16 = _parse_mls_vin_misc_16(d.pop("MlsVinMisc16", UNSET))

        def _parse_mls_vin_misc_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_17 = _parse_mls_vin_misc_17(d.pop("MlsVinMisc17", UNSET))

        def _parse_mls_vin_misc_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_18 = _parse_mls_vin_misc_18(d.pop("MlsVinMisc18", UNSET))

        def _parse_mls_vin_misc_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_19 = _parse_mls_vin_misc_19(d.pop("MlsVinMisc19", UNSET))

        def _parse_mls_vin_misc_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mls_vin_misc_20 = _parse_mls_vin_misc_20(d.pop("MlsVinMisc20", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhmlsvin = cls(
            sls_id=sls_id,
            unt_id=unt_id,
            vin=vin,
            cus_id=cus_id,
            cus_name=cus_name,
            ship_addr_1=ship_addr_1,
            ship_addr_2=ship_addr_2,
            ship_city=ship_city,
            ship_county=ship_county,
            ship_state=ship_state,
            ship_post=ship_post,
            ship_phone_1=ship_phone_1,
            itm_typ=itm_typ,
            skip=skip,
            count_items=count_items,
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
            amt_hold_back=amt_hold_back,
            amt_over_under_allowance=amt_over_under_allowance,
            amt_tire_credit=amt_tire_credit,
            amt_tire_discount=amt_tire_discount,
            amt_our_cost=amt_our_cost,
            amt_our_cost_estimate=amt_our_cost_estimate,
            amt_lien=amt_lien,
            lien_ven_id=lien_ven_id,
            lien_ven_name=lien_ven_name,
            lien_payoff_date_expire=lien_payoff_date_expire,
            lien_payoff_verifier=lien_payoff_verifier,
            lien_payoff_acct_nbr=lien_payoff_acct_nbr,
            lien_payoff_name=lien_payoff_name,
            tax_id=tax_id,
            excise_tax_auto=excise_tax_auto,
            unit_property_tax_auto=unit_property_tax_auto,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            condition=condition,
            typ_id=typ_id,
            unt_id_over_under=unt_id_over_under,
            mls_vin_misc_1=mls_vin_misc_1,
            mls_vin_misc_2=mls_vin_misc_2,
            mls_vin_misc_3=mls_vin_misc_3,
            mls_vin_misc_4=mls_vin_misc_4,
            mls_vin_misc_5=mls_vin_misc_5,
            mls_vin_misc_6=mls_vin_misc_6,
            mls_vin_misc_7=mls_vin_misc_7,
            mls_vin_misc_8=mls_vin_misc_8,
            mls_vin_misc_9=mls_vin_misc_9,
            mls_vin_misc_10=mls_vin_misc_10,
            mls_vin_misc_11=mls_vin_misc_11,
            mls_vin_misc_12=mls_vin_misc_12,
            mls_vin_misc_13=mls_vin_misc_13,
            mls_vin_misc_14=mls_vin_misc_14,
            mls_vin_misc_15=mls_vin_misc_15,
            mls_vin_misc_16=mls_vin_misc_16,
            mls_vin_misc_17=mls_vin_misc_17,
            mls_vin_misc_18=mls_vin_misc_18,
            mls_vin_misc_19=mls_vin_misc_19,
            mls_vin_misc_20=mls_vin_misc_20,
            ts=ts,
        )

        return vhmlsvin

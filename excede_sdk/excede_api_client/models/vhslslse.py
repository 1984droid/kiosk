from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHSLSLSE")


@_attrs_define
class VHSLSLSE:
    id: int | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    status: int | Unset = UNSET
    function_flags: int | Unset = UNSET
    amt_res_msrp: float | Unset = UNSET
    amt_res_pkg_disc: float | Unset = UNSET
    amt_res_adds: float | Unset = UNSET
    amt_res_ipos: float | Unset = UNSET
    amt_res_msrp_adj: float | Unset = UNSET
    amt_res_rate: float | Unset = UNSET
    amt_res_base_mileage: float | Unset = UNSET
    amt_res_gross: float | Unset = UNSET
    amt_res_excess_mileage: float | Unset = UNSET
    amt_res_excess_rate: float | Unset = UNSET
    amt_res_excess_charge: float | Unset = UNSET
    amt_res_inception_mileage: float | Unset = UNSET
    amt_res_inception_rate: float | Unset = UNSET
    amt_res_inception_charge: float | Unset = UNSET
    amt_res_actual: float | Unset = UNSET
    amt_cap_selling_price: float | Unset = UNSET
    amt_cap_adds: float | Unset = UNSET
    amt_cap_ipos: float | Unset = UNSET
    amt_cap_agreed_upon_value: float | Unset = UNSET
    amt_cap_cost_adj: float | Unset = UNSET
    amt_cap_cost_gross: float | Unset = UNSET
    amt_cap_prior_credit: float | Unset = UNSET
    amt_cap_luxury_tax: float | Unset = UNSET
    amt_cap_service_contracts: float | Unset = UNSET
    amt_cap_guaranteed_auto_protection: float | Unset = UNSET
    amt_cap_credit_life_insurance: float | Unset = UNSET
    amt_cap_disability_insurance: float | Unset = UNSET
    amt_cap_fee_dmv: float | Unset = UNSET
    amt_cap_fee_doc: float | Unset = UNSET
    amt_cap_fee_doc_tax: float | Unset = UNSET
    amt_cap_fee_acquisition: float | Unset = UNSET
    cap_other_1: None | str | Unset = UNSET
    amt_cap_other_1: float | Unset = UNSET
    cap_other_2: None | str | Unset = UNSET
    amt_cap_other_2: float | Unset = UNSET
    cap_other_3: None | str | Unset = UNSET
    amt_cap_other_3: float | Unset = UNSET
    cap_other_4: None | str | Unset = UNSET
    amt_cap_other_4: float | Unset = UNSET
    cap_other_5: None | str | Unset = UNSET
    amt_cap_other_5: float | Unset = UNSET
    amt_due: float | Unset = UNSET
    amt_due_cap_cost_red: float | Unset = UNSET
    amt_due_cap_cost_red_tax: float | Unset = UNSET
    amt_due_security_deposit: float | Unset = UNSET
    amt_due_fee_dmv: float | Unset = UNSET
    amt_due_fee_doc: float | Unset = UNSET
    amt_due_fee_doc_tax: float | Unset = UNSET
    amt_due_fee_acquisition: float | Unset = UNSET
    due_other_1: None | str | Unset = UNSET
    amt_due_other_1: float | Unset = UNSET
    due_other_2: None | str | Unset = UNSET
    amt_due_other_2: float | Unset = UNSET
    due_other_3: None | str | Unset = UNSET
    amt_due_other_3: float | Unset = UNSET
    due_other_4: None | str | Unset = UNSET
    amt_due_other_4: float | Unset = UNSET
    due_other_5: None | str | Unset = UNSET
    amt_due_other_5: float | Unset = UNSET
    amt_due_how: float | Unset = UNSET
    amt_how_cash_down: float | Unset = UNSET
    amt_how_rebates: float | Unset = UNSET
    amt_how_participation: float | Unset = UNSET
    how_other_1: None | str | Unset = UNSET
    amt_how_other_1: float | Unset = UNSET
    amt_trade_equity: float | Unset = UNSET
    amt_trade_1_actual: float | Unset = UNSET
    amt_trade_1_allowance: float | Unset = UNSET
    amt_trade_1_lien: float | Unset = UNSET
    amt_trade_2_actual: float | Unset = UNSET
    amt_trade_2_allowance: float | Unset = UNSET
    amt_trade_2_lien: float | Unset = UNSET
    amt_pmt_term: float | Unset = UNSET
    amt_pmts: float | Unset = UNSET
    amt_pmt_base: float | Unset = UNSET
    amt_pmt_depreciation: float | Unset = UNSET
    amt_pmt_rent: float | Unset = UNSET
    amt_pmt_money_ftr: float | Unset = UNSET
    amt_buy_money_ftr: float | Unset = UNSET
    amt_pmt_tax: float | Unset = UNSET
    amt_pmt: float | Unset = UNSET
    amt_hold_back: float | Unset = UNSET
    amt_reserve: float | Unset = UNSET
    amt_incentive: float | Unset = UNSET
    amt_bank: float | Unset = UNSET
    amt_fee_termination: float | Unset = UNSET
    amt_our_cost: float | Unset = UNSET
    amt_gross_cost: float | Unset = UNSET
    amt_cost_adds: float | Unset = UNSET
    amt_cost_ipos: float | Unset = UNSET
    amt_cost_guaranteed_auto_protection: float | Unset = UNSET
    amt_cost_credit_life_insurance: float | Unset = UNSET
    amt_cost_disability_insurance: float | Unset = UNSET
    amt_cost_service_contracts: float | Unset = UNSET
    amt_commission_spn_1: float | Unset = UNSET
    amt_commission_spn_2: float | Unset = UNSET
    amt_commission_mgr_spn_1: float | Unset = UNSET
    amt_commission_mgr_spn_2: float | Unset = UNSET
    amt_commission_fin: float | Unset = UNSET
    amt_commission_mgr: float | Unset = UNSET
    amt_front_gross_profit: float | Unset = UNSET
    amt_back_gross_profit: float | Unset = UNSET
    amt_gross_profit: float | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        status = self.status

        function_flags = self.function_flags

        amt_res_msrp = self.amt_res_msrp

        amt_res_pkg_disc = self.amt_res_pkg_disc

        amt_res_adds = self.amt_res_adds

        amt_res_ipos = self.amt_res_ipos

        amt_res_msrp_adj = self.amt_res_msrp_adj

        amt_res_rate = self.amt_res_rate

        amt_res_base_mileage = self.amt_res_base_mileage

        amt_res_gross = self.amt_res_gross

        amt_res_excess_mileage = self.amt_res_excess_mileage

        amt_res_excess_rate = self.amt_res_excess_rate

        amt_res_excess_charge = self.amt_res_excess_charge

        amt_res_inception_mileage = self.amt_res_inception_mileage

        amt_res_inception_rate = self.amt_res_inception_rate

        amt_res_inception_charge = self.amt_res_inception_charge

        amt_res_actual = self.amt_res_actual

        amt_cap_selling_price = self.amt_cap_selling_price

        amt_cap_adds = self.amt_cap_adds

        amt_cap_ipos = self.amt_cap_ipos

        amt_cap_agreed_upon_value = self.amt_cap_agreed_upon_value

        amt_cap_cost_adj = self.amt_cap_cost_adj

        amt_cap_cost_gross = self.amt_cap_cost_gross

        amt_cap_prior_credit = self.amt_cap_prior_credit

        amt_cap_luxury_tax = self.amt_cap_luxury_tax

        amt_cap_service_contracts = self.amt_cap_service_contracts

        amt_cap_guaranteed_auto_protection = self.amt_cap_guaranteed_auto_protection

        amt_cap_credit_life_insurance = self.amt_cap_credit_life_insurance

        amt_cap_disability_insurance = self.amt_cap_disability_insurance

        amt_cap_fee_dmv = self.amt_cap_fee_dmv

        amt_cap_fee_doc = self.amt_cap_fee_doc

        amt_cap_fee_doc_tax = self.amt_cap_fee_doc_tax

        amt_cap_fee_acquisition = self.amt_cap_fee_acquisition

        cap_other_1: None | str | Unset
        if isinstance(self.cap_other_1, Unset):
            cap_other_1 = UNSET
        else:
            cap_other_1 = self.cap_other_1

        amt_cap_other_1 = self.amt_cap_other_1

        cap_other_2: None | str | Unset
        if isinstance(self.cap_other_2, Unset):
            cap_other_2 = UNSET
        else:
            cap_other_2 = self.cap_other_2

        amt_cap_other_2 = self.amt_cap_other_2

        cap_other_3: None | str | Unset
        if isinstance(self.cap_other_3, Unset):
            cap_other_3 = UNSET
        else:
            cap_other_3 = self.cap_other_3

        amt_cap_other_3 = self.amt_cap_other_3

        cap_other_4: None | str | Unset
        if isinstance(self.cap_other_4, Unset):
            cap_other_4 = UNSET
        else:
            cap_other_4 = self.cap_other_4

        amt_cap_other_4 = self.amt_cap_other_4

        cap_other_5: None | str | Unset
        if isinstance(self.cap_other_5, Unset):
            cap_other_5 = UNSET
        else:
            cap_other_5 = self.cap_other_5

        amt_cap_other_5 = self.amt_cap_other_5

        amt_due = self.amt_due

        amt_due_cap_cost_red = self.amt_due_cap_cost_red

        amt_due_cap_cost_red_tax = self.amt_due_cap_cost_red_tax

        amt_due_security_deposit = self.amt_due_security_deposit

        amt_due_fee_dmv = self.amt_due_fee_dmv

        amt_due_fee_doc = self.amt_due_fee_doc

        amt_due_fee_doc_tax = self.amt_due_fee_doc_tax

        amt_due_fee_acquisition = self.amt_due_fee_acquisition

        due_other_1: None | str | Unset
        if isinstance(self.due_other_1, Unset):
            due_other_1 = UNSET
        else:
            due_other_1 = self.due_other_1

        amt_due_other_1 = self.amt_due_other_1

        due_other_2: None | str | Unset
        if isinstance(self.due_other_2, Unset):
            due_other_2 = UNSET
        else:
            due_other_2 = self.due_other_2

        amt_due_other_2 = self.amt_due_other_2

        due_other_3: None | str | Unset
        if isinstance(self.due_other_3, Unset):
            due_other_3 = UNSET
        else:
            due_other_3 = self.due_other_3

        amt_due_other_3 = self.amt_due_other_3

        due_other_4: None | str | Unset
        if isinstance(self.due_other_4, Unset):
            due_other_4 = UNSET
        else:
            due_other_4 = self.due_other_4

        amt_due_other_4 = self.amt_due_other_4

        due_other_5: None | str | Unset
        if isinstance(self.due_other_5, Unset):
            due_other_5 = UNSET
        else:
            due_other_5 = self.due_other_5

        amt_due_other_5 = self.amt_due_other_5

        amt_due_how = self.amt_due_how

        amt_how_cash_down = self.amt_how_cash_down

        amt_how_rebates = self.amt_how_rebates

        amt_how_participation = self.amt_how_participation

        how_other_1: None | str | Unset
        if isinstance(self.how_other_1, Unset):
            how_other_1 = UNSET
        else:
            how_other_1 = self.how_other_1

        amt_how_other_1 = self.amt_how_other_1

        amt_trade_equity = self.amt_trade_equity

        amt_trade_1_actual = self.amt_trade_1_actual

        amt_trade_1_allowance = self.amt_trade_1_allowance

        amt_trade_1_lien = self.amt_trade_1_lien

        amt_trade_2_actual = self.amt_trade_2_actual

        amt_trade_2_allowance = self.amt_trade_2_allowance

        amt_trade_2_lien = self.amt_trade_2_lien

        amt_pmt_term = self.amt_pmt_term

        amt_pmts = self.amt_pmts

        amt_pmt_base = self.amt_pmt_base

        amt_pmt_depreciation = self.amt_pmt_depreciation

        amt_pmt_rent = self.amt_pmt_rent

        amt_pmt_money_ftr = self.amt_pmt_money_ftr

        amt_buy_money_ftr = self.amt_buy_money_ftr

        amt_pmt_tax = self.amt_pmt_tax

        amt_pmt = self.amt_pmt

        amt_hold_back = self.amt_hold_back

        amt_reserve = self.amt_reserve

        amt_incentive = self.amt_incentive

        amt_bank = self.amt_bank

        amt_fee_termination = self.amt_fee_termination

        amt_our_cost = self.amt_our_cost

        amt_gross_cost = self.amt_gross_cost

        amt_cost_adds = self.amt_cost_adds

        amt_cost_ipos = self.amt_cost_ipos

        amt_cost_guaranteed_auto_protection = self.amt_cost_guaranteed_auto_protection

        amt_cost_credit_life_insurance = self.amt_cost_credit_life_insurance

        amt_cost_disability_insurance = self.amt_cost_disability_insurance

        amt_cost_service_contracts = self.amt_cost_service_contracts

        amt_commission_spn_1 = self.amt_commission_spn_1

        amt_commission_spn_2 = self.amt_commission_spn_2

        amt_commission_mgr_spn_1 = self.amt_commission_mgr_spn_1

        amt_commission_mgr_spn_2 = self.amt_commission_mgr_spn_2

        amt_commission_fin = self.amt_commission_fin

        amt_commission_mgr = self.amt_commission_mgr

        amt_front_gross_profit = self.amt_front_gross_profit

        amt_back_gross_profit = self.amt_back_gross_profit

        amt_gross_profit = self.amt_gross_profit

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if status is not UNSET:
            field_dict["Status"] = status
        if function_flags is not UNSET:
            field_dict["FunctionFlags"] = function_flags
        if amt_res_msrp is not UNSET:
            field_dict["AmtResMSRP"] = amt_res_msrp
        if amt_res_pkg_disc is not UNSET:
            field_dict["AmtResPkgDisc"] = amt_res_pkg_disc
        if amt_res_adds is not UNSET:
            field_dict["AmtResAdds"] = amt_res_adds
        if amt_res_ipos is not UNSET:
            field_dict["AmtResIpos"] = amt_res_ipos
        if amt_res_msrp_adj is not UNSET:
            field_dict["AmtResMSRPAdj"] = amt_res_msrp_adj
        if amt_res_rate is not UNSET:
            field_dict["AmtResRate"] = amt_res_rate
        if amt_res_base_mileage is not UNSET:
            field_dict["AmtResBaseMileage"] = amt_res_base_mileage
        if amt_res_gross is not UNSET:
            field_dict["AmtResGross"] = amt_res_gross
        if amt_res_excess_mileage is not UNSET:
            field_dict["AmtResExcessMileage"] = amt_res_excess_mileage
        if amt_res_excess_rate is not UNSET:
            field_dict["AmtResExcessRate"] = amt_res_excess_rate
        if amt_res_excess_charge is not UNSET:
            field_dict["AmtResExcessCharge"] = amt_res_excess_charge
        if amt_res_inception_mileage is not UNSET:
            field_dict["AmtResInceptionMileage"] = amt_res_inception_mileage
        if amt_res_inception_rate is not UNSET:
            field_dict["AmtResInceptionRate"] = amt_res_inception_rate
        if amt_res_inception_charge is not UNSET:
            field_dict["AmtResInceptionCharge"] = amt_res_inception_charge
        if amt_res_actual is not UNSET:
            field_dict["AmtResActual"] = amt_res_actual
        if amt_cap_selling_price is not UNSET:
            field_dict["AmtCapSellingPrice"] = amt_cap_selling_price
        if amt_cap_adds is not UNSET:
            field_dict["AmtCapAdds"] = amt_cap_adds
        if amt_cap_ipos is not UNSET:
            field_dict["AmtCapIpos"] = amt_cap_ipos
        if amt_cap_agreed_upon_value is not UNSET:
            field_dict["AmtCapAgreedUponValue"] = amt_cap_agreed_upon_value
        if amt_cap_cost_adj is not UNSET:
            field_dict["AmtCapCostAdj"] = amt_cap_cost_adj
        if amt_cap_cost_gross is not UNSET:
            field_dict["AmtCapCostGross"] = amt_cap_cost_gross
        if amt_cap_prior_credit is not UNSET:
            field_dict["AmtCapPriorCredit"] = amt_cap_prior_credit
        if amt_cap_luxury_tax is not UNSET:
            field_dict["AmtCapLuxuryTax"] = amt_cap_luxury_tax
        if amt_cap_service_contracts is not UNSET:
            field_dict["AmtCapServiceContracts"] = amt_cap_service_contracts
        if amt_cap_guaranteed_auto_protection is not UNSET:
            field_dict["AmtCapGuaranteedAutoProtection"] = amt_cap_guaranteed_auto_protection
        if amt_cap_credit_life_insurance is not UNSET:
            field_dict["AmtCapCreditLifeInsurance"] = amt_cap_credit_life_insurance
        if amt_cap_disability_insurance is not UNSET:
            field_dict["AmtCapDisabilityInsurance"] = amt_cap_disability_insurance
        if amt_cap_fee_dmv is not UNSET:
            field_dict["AmtCapFeeDMV"] = amt_cap_fee_dmv
        if amt_cap_fee_doc is not UNSET:
            field_dict["AmtCapFeeDoc"] = amt_cap_fee_doc
        if amt_cap_fee_doc_tax is not UNSET:
            field_dict["AmtCapFeeDocTax"] = amt_cap_fee_doc_tax
        if amt_cap_fee_acquisition is not UNSET:
            field_dict["AmtCapFeeAcquisition"] = amt_cap_fee_acquisition
        if cap_other_1 is not UNSET:
            field_dict["CapOther1"] = cap_other_1
        if amt_cap_other_1 is not UNSET:
            field_dict["AmtCapOther1"] = amt_cap_other_1
        if cap_other_2 is not UNSET:
            field_dict["CapOther2"] = cap_other_2
        if amt_cap_other_2 is not UNSET:
            field_dict["AmtCapOther2"] = amt_cap_other_2
        if cap_other_3 is not UNSET:
            field_dict["CapOther3"] = cap_other_3
        if amt_cap_other_3 is not UNSET:
            field_dict["AmtCapOther3"] = amt_cap_other_3
        if cap_other_4 is not UNSET:
            field_dict["CapOther4"] = cap_other_4
        if amt_cap_other_4 is not UNSET:
            field_dict["AmtCapOther4"] = amt_cap_other_4
        if cap_other_5 is not UNSET:
            field_dict["CapOther5"] = cap_other_5
        if amt_cap_other_5 is not UNSET:
            field_dict["AmtCapOther5"] = amt_cap_other_5
        if amt_due is not UNSET:
            field_dict["AmtDue"] = amt_due
        if amt_due_cap_cost_red is not UNSET:
            field_dict["AmtDueCapCostRed"] = amt_due_cap_cost_red
        if amt_due_cap_cost_red_tax is not UNSET:
            field_dict["AmtDueCapCostRedTax"] = amt_due_cap_cost_red_tax
        if amt_due_security_deposit is not UNSET:
            field_dict["AmtDueSecurityDeposit"] = amt_due_security_deposit
        if amt_due_fee_dmv is not UNSET:
            field_dict["AmtDueFeeDMV"] = amt_due_fee_dmv
        if amt_due_fee_doc is not UNSET:
            field_dict["AmtDueFeeDoc"] = amt_due_fee_doc
        if amt_due_fee_doc_tax is not UNSET:
            field_dict["AmtDueFeeDocTax"] = amt_due_fee_doc_tax
        if amt_due_fee_acquisition is not UNSET:
            field_dict["AmtDueFeeAcquisition"] = amt_due_fee_acquisition
        if due_other_1 is not UNSET:
            field_dict["DueOther1"] = due_other_1
        if amt_due_other_1 is not UNSET:
            field_dict["AmtDueOther1"] = amt_due_other_1
        if due_other_2 is not UNSET:
            field_dict["DueOther2"] = due_other_2
        if amt_due_other_2 is not UNSET:
            field_dict["AmtDueOther2"] = amt_due_other_2
        if due_other_3 is not UNSET:
            field_dict["DueOther3"] = due_other_3
        if amt_due_other_3 is not UNSET:
            field_dict["AmtDueOther3"] = amt_due_other_3
        if due_other_4 is not UNSET:
            field_dict["DueOther4"] = due_other_4
        if amt_due_other_4 is not UNSET:
            field_dict["AmtDueOther4"] = amt_due_other_4
        if due_other_5 is not UNSET:
            field_dict["DueOther5"] = due_other_5
        if amt_due_other_5 is not UNSET:
            field_dict["AmtDueOther5"] = amt_due_other_5
        if amt_due_how is not UNSET:
            field_dict["AmtDueHow"] = amt_due_how
        if amt_how_cash_down is not UNSET:
            field_dict["AmtHowCashDown"] = amt_how_cash_down
        if amt_how_rebates is not UNSET:
            field_dict["AmtHowRebates"] = amt_how_rebates
        if amt_how_participation is not UNSET:
            field_dict["AmtHowParticipation"] = amt_how_participation
        if how_other_1 is not UNSET:
            field_dict["HowOther1"] = how_other_1
        if amt_how_other_1 is not UNSET:
            field_dict["AmtHowOther1"] = amt_how_other_1
        if amt_trade_equity is not UNSET:
            field_dict["AmtTradeEquity"] = amt_trade_equity
        if amt_trade_1_actual is not UNSET:
            field_dict["AmtTrade1Actual"] = amt_trade_1_actual
        if amt_trade_1_allowance is not UNSET:
            field_dict["AmtTrade1Allowance"] = amt_trade_1_allowance
        if amt_trade_1_lien is not UNSET:
            field_dict["AmtTrade1Lien"] = amt_trade_1_lien
        if amt_trade_2_actual is not UNSET:
            field_dict["AmtTrade2Actual"] = amt_trade_2_actual
        if amt_trade_2_allowance is not UNSET:
            field_dict["AmtTrade2Allowance"] = amt_trade_2_allowance
        if amt_trade_2_lien is not UNSET:
            field_dict["AmtTrade2Lien"] = amt_trade_2_lien
        if amt_pmt_term is not UNSET:
            field_dict["AmtPmtTerm"] = amt_pmt_term
        if amt_pmts is not UNSET:
            field_dict["AmtPmts"] = amt_pmts
        if amt_pmt_base is not UNSET:
            field_dict["AmtPmtBase"] = amt_pmt_base
        if amt_pmt_depreciation is not UNSET:
            field_dict["AmtPmtDepreciation"] = amt_pmt_depreciation
        if amt_pmt_rent is not UNSET:
            field_dict["AmtPmtRent"] = amt_pmt_rent
        if amt_pmt_money_ftr is not UNSET:
            field_dict["AmtPmtMoneyFtr"] = amt_pmt_money_ftr
        if amt_buy_money_ftr is not UNSET:
            field_dict["AmtBuyMoneyFtr"] = amt_buy_money_ftr
        if amt_pmt_tax is not UNSET:
            field_dict["AmtPmtTax"] = amt_pmt_tax
        if amt_pmt is not UNSET:
            field_dict["AmtPmt"] = amt_pmt
        if amt_hold_back is not UNSET:
            field_dict["AmtHoldBack"] = amt_hold_back
        if amt_reserve is not UNSET:
            field_dict["AmtReserve"] = amt_reserve
        if amt_incentive is not UNSET:
            field_dict["AmtIncentive"] = amt_incentive
        if amt_bank is not UNSET:
            field_dict["AmtBank"] = amt_bank
        if amt_fee_termination is not UNSET:
            field_dict["AmtFeeTermination"] = amt_fee_termination
        if amt_our_cost is not UNSET:
            field_dict["AmtOurCost"] = amt_our_cost
        if amt_gross_cost is not UNSET:
            field_dict["AmtGrossCost"] = amt_gross_cost
        if amt_cost_adds is not UNSET:
            field_dict["AmtCostAdds"] = amt_cost_adds
        if amt_cost_ipos is not UNSET:
            field_dict["AmtCostIpos"] = amt_cost_ipos
        if amt_cost_guaranteed_auto_protection is not UNSET:
            field_dict["AmtCostGuaranteedAutoProtection"] = amt_cost_guaranteed_auto_protection
        if amt_cost_credit_life_insurance is not UNSET:
            field_dict["AmtCostCreditLifeInsurance"] = amt_cost_credit_life_insurance
        if amt_cost_disability_insurance is not UNSET:
            field_dict["AmtCostDisabilityInsurance"] = amt_cost_disability_insurance
        if amt_cost_service_contracts is not UNSET:
            field_dict["AmtCostServiceContracts"] = amt_cost_service_contracts
        if amt_commission_spn_1 is not UNSET:
            field_dict["AmtCommissionSpn1"] = amt_commission_spn_1
        if amt_commission_spn_2 is not UNSET:
            field_dict["AmtCommissionSpn2"] = amt_commission_spn_2
        if amt_commission_mgr_spn_1 is not UNSET:
            field_dict["AmtCommissionMgrSpn1"] = amt_commission_mgr_spn_1
        if amt_commission_mgr_spn_2 is not UNSET:
            field_dict["AmtCommissionMgrSpn2"] = amt_commission_mgr_spn_2
        if amt_commission_fin is not UNSET:
            field_dict["AmtCommissionFin"] = amt_commission_fin
        if amt_commission_mgr is not UNSET:
            field_dict["AmtCommissionMgr"] = amt_commission_mgr
        if amt_front_gross_profit is not UNSET:
            field_dict["AmtFrontGrossProfit"] = amt_front_gross_profit
        if amt_back_gross_profit is not UNSET:
            field_dict["AmtBackGrossProfit"] = amt_back_gross_profit
        if amt_gross_profit is not UNSET:
            field_dict["AmtGrossProfit"] = amt_gross_profit
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        status = d.pop("Status", UNSET)

        function_flags = d.pop("FunctionFlags", UNSET)

        amt_res_msrp = d.pop("AmtResMSRP", UNSET)

        amt_res_pkg_disc = d.pop("AmtResPkgDisc", UNSET)

        amt_res_adds = d.pop("AmtResAdds", UNSET)

        amt_res_ipos = d.pop("AmtResIpos", UNSET)

        amt_res_msrp_adj = d.pop("AmtResMSRPAdj", UNSET)

        amt_res_rate = d.pop("AmtResRate", UNSET)

        amt_res_base_mileage = d.pop("AmtResBaseMileage", UNSET)

        amt_res_gross = d.pop("AmtResGross", UNSET)

        amt_res_excess_mileage = d.pop("AmtResExcessMileage", UNSET)

        amt_res_excess_rate = d.pop("AmtResExcessRate", UNSET)

        amt_res_excess_charge = d.pop("AmtResExcessCharge", UNSET)

        amt_res_inception_mileage = d.pop("AmtResInceptionMileage", UNSET)

        amt_res_inception_rate = d.pop("AmtResInceptionRate", UNSET)

        amt_res_inception_charge = d.pop("AmtResInceptionCharge", UNSET)

        amt_res_actual = d.pop("AmtResActual", UNSET)

        amt_cap_selling_price = d.pop("AmtCapSellingPrice", UNSET)

        amt_cap_adds = d.pop("AmtCapAdds", UNSET)

        amt_cap_ipos = d.pop("AmtCapIpos", UNSET)

        amt_cap_agreed_upon_value = d.pop("AmtCapAgreedUponValue", UNSET)

        amt_cap_cost_adj = d.pop("AmtCapCostAdj", UNSET)

        amt_cap_cost_gross = d.pop("AmtCapCostGross", UNSET)

        amt_cap_prior_credit = d.pop("AmtCapPriorCredit", UNSET)

        amt_cap_luxury_tax = d.pop("AmtCapLuxuryTax", UNSET)

        amt_cap_service_contracts = d.pop("AmtCapServiceContracts", UNSET)

        amt_cap_guaranteed_auto_protection = d.pop("AmtCapGuaranteedAutoProtection", UNSET)

        amt_cap_credit_life_insurance = d.pop("AmtCapCreditLifeInsurance", UNSET)

        amt_cap_disability_insurance = d.pop("AmtCapDisabilityInsurance", UNSET)

        amt_cap_fee_dmv = d.pop("AmtCapFeeDMV", UNSET)

        amt_cap_fee_doc = d.pop("AmtCapFeeDoc", UNSET)

        amt_cap_fee_doc_tax = d.pop("AmtCapFeeDocTax", UNSET)

        amt_cap_fee_acquisition = d.pop("AmtCapFeeAcquisition", UNSET)

        def _parse_cap_other_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cap_other_1 = _parse_cap_other_1(d.pop("CapOther1", UNSET))

        amt_cap_other_1 = d.pop("AmtCapOther1", UNSET)

        def _parse_cap_other_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cap_other_2 = _parse_cap_other_2(d.pop("CapOther2", UNSET))

        amt_cap_other_2 = d.pop("AmtCapOther2", UNSET)

        def _parse_cap_other_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cap_other_3 = _parse_cap_other_3(d.pop("CapOther3", UNSET))

        amt_cap_other_3 = d.pop("AmtCapOther3", UNSET)

        def _parse_cap_other_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cap_other_4 = _parse_cap_other_4(d.pop("CapOther4", UNSET))

        amt_cap_other_4 = d.pop("AmtCapOther4", UNSET)

        def _parse_cap_other_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cap_other_5 = _parse_cap_other_5(d.pop("CapOther5", UNSET))

        amt_cap_other_5 = d.pop("AmtCapOther5", UNSET)

        amt_due = d.pop("AmtDue", UNSET)

        amt_due_cap_cost_red = d.pop("AmtDueCapCostRed", UNSET)

        amt_due_cap_cost_red_tax = d.pop("AmtDueCapCostRedTax", UNSET)

        amt_due_security_deposit = d.pop("AmtDueSecurityDeposit", UNSET)

        amt_due_fee_dmv = d.pop("AmtDueFeeDMV", UNSET)

        amt_due_fee_doc = d.pop("AmtDueFeeDoc", UNSET)

        amt_due_fee_doc_tax = d.pop("AmtDueFeeDocTax", UNSET)

        amt_due_fee_acquisition = d.pop("AmtDueFeeAcquisition", UNSET)

        def _parse_due_other_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        due_other_1 = _parse_due_other_1(d.pop("DueOther1", UNSET))

        amt_due_other_1 = d.pop("AmtDueOther1", UNSET)

        def _parse_due_other_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        due_other_2 = _parse_due_other_2(d.pop("DueOther2", UNSET))

        amt_due_other_2 = d.pop("AmtDueOther2", UNSET)

        def _parse_due_other_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        due_other_3 = _parse_due_other_3(d.pop("DueOther3", UNSET))

        amt_due_other_3 = d.pop("AmtDueOther3", UNSET)

        def _parse_due_other_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        due_other_4 = _parse_due_other_4(d.pop("DueOther4", UNSET))

        amt_due_other_4 = d.pop("AmtDueOther4", UNSET)

        def _parse_due_other_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        due_other_5 = _parse_due_other_5(d.pop("DueOther5", UNSET))

        amt_due_other_5 = d.pop("AmtDueOther5", UNSET)

        amt_due_how = d.pop("AmtDueHow", UNSET)

        amt_how_cash_down = d.pop("AmtHowCashDown", UNSET)

        amt_how_rebates = d.pop("AmtHowRebates", UNSET)

        amt_how_participation = d.pop("AmtHowParticipation", UNSET)

        def _parse_how_other_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        how_other_1 = _parse_how_other_1(d.pop("HowOther1", UNSET))

        amt_how_other_1 = d.pop("AmtHowOther1", UNSET)

        amt_trade_equity = d.pop("AmtTradeEquity", UNSET)

        amt_trade_1_actual = d.pop("AmtTrade1Actual", UNSET)

        amt_trade_1_allowance = d.pop("AmtTrade1Allowance", UNSET)

        amt_trade_1_lien = d.pop("AmtTrade1Lien", UNSET)

        amt_trade_2_actual = d.pop("AmtTrade2Actual", UNSET)

        amt_trade_2_allowance = d.pop("AmtTrade2Allowance", UNSET)

        amt_trade_2_lien = d.pop("AmtTrade2Lien", UNSET)

        amt_pmt_term = d.pop("AmtPmtTerm", UNSET)

        amt_pmts = d.pop("AmtPmts", UNSET)

        amt_pmt_base = d.pop("AmtPmtBase", UNSET)

        amt_pmt_depreciation = d.pop("AmtPmtDepreciation", UNSET)

        amt_pmt_rent = d.pop("AmtPmtRent", UNSET)

        amt_pmt_money_ftr = d.pop("AmtPmtMoneyFtr", UNSET)

        amt_buy_money_ftr = d.pop("AmtBuyMoneyFtr", UNSET)

        amt_pmt_tax = d.pop("AmtPmtTax", UNSET)

        amt_pmt = d.pop("AmtPmt", UNSET)

        amt_hold_back = d.pop("AmtHoldBack", UNSET)

        amt_reserve = d.pop("AmtReserve", UNSET)

        amt_incentive = d.pop("AmtIncentive", UNSET)

        amt_bank = d.pop("AmtBank", UNSET)

        amt_fee_termination = d.pop("AmtFeeTermination", UNSET)

        amt_our_cost = d.pop("AmtOurCost", UNSET)

        amt_gross_cost = d.pop("AmtGrossCost", UNSET)

        amt_cost_adds = d.pop("AmtCostAdds", UNSET)

        amt_cost_ipos = d.pop("AmtCostIpos", UNSET)

        amt_cost_guaranteed_auto_protection = d.pop("AmtCostGuaranteedAutoProtection", UNSET)

        amt_cost_credit_life_insurance = d.pop("AmtCostCreditLifeInsurance", UNSET)

        amt_cost_disability_insurance = d.pop("AmtCostDisabilityInsurance", UNSET)

        amt_cost_service_contracts = d.pop("AmtCostServiceContracts", UNSET)

        amt_commission_spn_1 = d.pop("AmtCommissionSpn1", UNSET)

        amt_commission_spn_2 = d.pop("AmtCommissionSpn2", UNSET)

        amt_commission_mgr_spn_1 = d.pop("AmtCommissionMgrSpn1", UNSET)

        amt_commission_mgr_spn_2 = d.pop("AmtCommissionMgrSpn2", UNSET)

        amt_commission_fin = d.pop("AmtCommissionFin", UNSET)

        amt_commission_mgr = d.pop("AmtCommissionMgr", UNSET)

        amt_front_gross_profit = d.pop("AmtFrontGrossProfit", UNSET)

        amt_back_gross_profit = d.pop("AmtBackGrossProfit", UNSET)

        amt_gross_profit = d.pop("AmtGrossProfit", UNSET)

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhslslse = cls(
            id=id,
            sls_id=sls_id,
            status=status,
            function_flags=function_flags,
            amt_res_msrp=amt_res_msrp,
            amt_res_pkg_disc=amt_res_pkg_disc,
            amt_res_adds=amt_res_adds,
            amt_res_ipos=amt_res_ipos,
            amt_res_msrp_adj=amt_res_msrp_adj,
            amt_res_rate=amt_res_rate,
            amt_res_base_mileage=amt_res_base_mileage,
            amt_res_gross=amt_res_gross,
            amt_res_excess_mileage=amt_res_excess_mileage,
            amt_res_excess_rate=amt_res_excess_rate,
            amt_res_excess_charge=amt_res_excess_charge,
            amt_res_inception_mileage=amt_res_inception_mileage,
            amt_res_inception_rate=amt_res_inception_rate,
            amt_res_inception_charge=amt_res_inception_charge,
            amt_res_actual=amt_res_actual,
            amt_cap_selling_price=amt_cap_selling_price,
            amt_cap_adds=amt_cap_adds,
            amt_cap_ipos=amt_cap_ipos,
            amt_cap_agreed_upon_value=amt_cap_agreed_upon_value,
            amt_cap_cost_adj=amt_cap_cost_adj,
            amt_cap_cost_gross=amt_cap_cost_gross,
            amt_cap_prior_credit=amt_cap_prior_credit,
            amt_cap_luxury_tax=amt_cap_luxury_tax,
            amt_cap_service_contracts=amt_cap_service_contracts,
            amt_cap_guaranteed_auto_protection=amt_cap_guaranteed_auto_protection,
            amt_cap_credit_life_insurance=amt_cap_credit_life_insurance,
            amt_cap_disability_insurance=amt_cap_disability_insurance,
            amt_cap_fee_dmv=amt_cap_fee_dmv,
            amt_cap_fee_doc=amt_cap_fee_doc,
            amt_cap_fee_doc_tax=amt_cap_fee_doc_tax,
            amt_cap_fee_acquisition=amt_cap_fee_acquisition,
            cap_other_1=cap_other_1,
            amt_cap_other_1=amt_cap_other_1,
            cap_other_2=cap_other_2,
            amt_cap_other_2=amt_cap_other_2,
            cap_other_3=cap_other_3,
            amt_cap_other_3=amt_cap_other_3,
            cap_other_4=cap_other_4,
            amt_cap_other_4=amt_cap_other_4,
            cap_other_5=cap_other_5,
            amt_cap_other_5=amt_cap_other_5,
            amt_due=amt_due,
            amt_due_cap_cost_red=amt_due_cap_cost_red,
            amt_due_cap_cost_red_tax=amt_due_cap_cost_red_tax,
            amt_due_security_deposit=amt_due_security_deposit,
            amt_due_fee_dmv=amt_due_fee_dmv,
            amt_due_fee_doc=amt_due_fee_doc,
            amt_due_fee_doc_tax=amt_due_fee_doc_tax,
            amt_due_fee_acquisition=amt_due_fee_acquisition,
            due_other_1=due_other_1,
            amt_due_other_1=amt_due_other_1,
            due_other_2=due_other_2,
            amt_due_other_2=amt_due_other_2,
            due_other_3=due_other_3,
            amt_due_other_3=amt_due_other_3,
            due_other_4=due_other_4,
            amt_due_other_4=amt_due_other_4,
            due_other_5=due_other_5,
            amt_due_other_5=amt_due_other_5,
            amt_due_how=amt_due_how,
            amt_how_cash_down=amt_how_cash_down,
            amt_how_rebates=amt_how_rebates,
            amt_how_participation=amt_how_participation,
            how_other_1=how_other_1,
            amt_how_other_1=amt_how_other_1,
            amt_trade_equity=amt_trade_equity,
            amt_trade_1_actual=amt_trade_1_actual,
            amt_trade_1_allowance=amt_trade_1_allowance,
            amt_trade_1_lien=amt_trade_1_lien,
            amt_trade_2_actual=amt_trade_2_actual,
            amt_trade_2_allowance=amt_trade_2_allowance,
            amt_trade_2_lien=amt_trade_2_lien,
            amt_pmt_term=amt_pmt_term,
            amt_pmts=amt_pmts,
            amt_pmt_base=amt_pmt_base,
            amt_pmt_depreciation=amt_pmt_depreciation,
            amt_pmt_rent=amt_pmt_rent,
            amt_pmt_money_ftr=amt_pmt_money_ftr,
            amt_buy_money_ftr=amt_buy_money_ftr,
            amt_pmt_tax=amt_pmt_tax,
            amt_pmt=amt_pmt,
            amt_hold_back=amt_hold_back,
            amt_reserve=amt_reserve,
            amt_incentive=amt_incentive,
            amt_bank=amt_bank,
            amt_fee_termination=amt_fee_termination,
            amt_our_cost=amt_our_cost,
            amt_gross_cost=amt_gross_cost,
            amt_cost_adds=amt_cost_adds,
            amt_cost_ipos=amt_cost_ipos,
            amt_cost_guaranteed_auto_protection=amt_cost_guaranteed_auto_protection,
            amt_cost_credit_life_insurance=amt_cost_credit_life_insurance,
            amt_cost_disability_insurance=amt_cost_disability_insurance,
            amt_cost_service_contracts=amt_cost_service_contracts,
            amt_commission_spn_1=amt_commission_spn_1,
            amt_commission_spn_2=amt_commission_spn_2,
            amt_commission_mgr_spn_1=amt_commission_mgr_spn_1,
            amt_commission_mgr_spn_2=amt_commission_mgr_spn_2,
            amt_commission_fin=amt_commission_fin,
            amt_commission_mgr=amt_commission_mgr,
            amt_front_gross_profit=amt_front_gross_profit,
            amt_back_gross_profit=amt_back_gross_profit,
            amt_gross_profit=amt_gross_profit,
            date_update=date_update,
            ts=ts,
        )

        return vhslslse

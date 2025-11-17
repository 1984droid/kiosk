from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHSLSFIN")


@_attrs_define
class VHSLSFIN:
    id: int | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    status: int | Unset = UNSET
    function_flags: int | Unset = UNSET
    amt_financed: float | Unset = UNSET
    amt_total_price: float | Unset = UNSET
    amt_selling_price: float | Unset = UNSET
    amt_adds: float | Unset = UNSET
    amt_ipos: float | Unset = UNSET
    amt_price_vehicle: float | Unset = UNSET
    amt_prior_credit: float | Unset = UNSET
    amt_tax: float | Unset = UNSET
    amt_luxury_tax: float | Unset = UNSET
    amt_excise_tax: float | Unset = UNSET
    amt_service_contracts: float | Unset = UNSET
    amt_guaranteed_auto_protection: float | Unset = UNSET
    amt_credit_life_insurance: float | Unset = UNSET
    amt_disability_insurance: float | Unset = UNSET
    amt_fee_dmv: float | Unset = UNSET
    amt_fee_doc: float | Unset = UNSET
    amt_fee_doc_tax: float | Unset = UNSET
    amt_our_fee_smog: float | Unset = UNSET
    amt_our_fee_smog_tax: float | Unset = UNSET
    amt_fee_smog: float | Unset = UNSET
    other_1: None | str | Unset = UNSET
    amt_other_1: float | Unset = UNSET
    other_2: None | str | Unset = UNSET
    amt_other_2: float | Unset = UNSET
    other_3: None | str | Unset = UNSET
    amt_other_3: float | Unset = UNSET
    other_4: None | str | Unset = UNSET
    amt_other_4: float | Unset = UNSET
    other_5: None | str | Unset = UNSET
    amt_other_5: float | Unset = UNSET
    amt_total_down: float | Unset = UNSET
    amt_cash_down: float | Unset = UNSET
    amt_rebates: float | Unset = UNSET
    amt_participation: float | Unset = UNSET
    down_other_1: None | str | Unset = UNSET
    amt_down_other_1: float | Unset = UNSET
    amt_trade_equity: float | Unset = UNSET
    amt_trade_1_actual: float | Unset = UNSET
    amt_trade_1_allowance: float | Unset = UNSET
    amt_trade_1_lien: float | Unset = UNSET
    amt_trade_2_actual: float | Unset = UNSET
    amt_trade_2_allowance: float | Unset = UNSET
    amt_trade_2_lien: float | Unset = UNSET
    amt_pmt: float | Unset = UNSET
    amt_pmt_term: float | Unset = UNSET
    amt_pmts: float | Unset = UNSET
    amt_pmt_money_rate: float | Unset = UNSET
    amt_buy_money_rate: float | Unset = UNSET
    amt_pmt_residual: float | Unset = UNSET
    amt_hold_back: float | Unset = UNSET
    amt_reserve: float | Unset = UNSET
    amt_incentive: float | Unset = UNSET
    amt_bank: float | Unset = UNSET
    amt_msrp: float | Unset = UNSET
    amt_tire_credit: float | Unset = UNSET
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

        amt_financed = self.amt_financed

        amt_total_price = self.amt_total_price

        amt_selling_price = self.amt_selling_price

        amt_adds = self.amt_adds

        amt_ipos = self.amt_ipos

        amt_price_vehicle = self.amt_price_vehicle

        amt_prior_credit = self.amt_prior_credit

        amt_tax = self.amt_tax

        amt_luxury_tax = self.amt_luxury_tax

        amt_excise_tax = self.amt_excise_tax

        amt_service_contracts = self.amt_service_contracts

        amt_guaranteed_auto_protection = self.amt_guaranteed_auto_protection

        amt_credit_life_insurance = self.amt_credit_life_insurance

        amt_disability_insurance = self.amt_disability_insurance

        amt_fee_dmv = self.amt_fee_dmv

        amt_fee_doc = self.amt_fee_doc

        amt_fee_doc_tax = self.amt_fee_doc_tax

        amt_our_fee_smog = self.amt_our_fee_smog

        amt_our_fee_smog_tax = self.amt_our_fee_smog_tax

        amt_fee_smog = self.amt_fee_smog

        other_1: None | str | Unset
        if isinstance(self.other_1, Unset):
            other_1 = UNSET
        else:
            other_1 = self.other_1

        amt_other_1 = self.amt_other_1

        other_2: None | str | Unset
        if isinstance(self.other_2, Unset):
            other_2 = UNSET
        else:
            other_2 = self.other_2

        amt_other_2 = self.amt_other_2

        other_3: None | str | Unset
        if isinstance(self.other_3, Unset):
            other_3 = UNSET
        else:
            other_3 = self.other_3

        amt_other_3 = self.amt_other_3

        other_4: None | str | Unset
        if isinstance(self.other_4, Unset):
            other_4 = UNSET
        else:
            other_4 = self.other_4

        amt_other_4 = self.amt_other_4

        other_5: None | str | Unset
        if isinstance(self.other_5, Unset):
            other_5 = UNSET
        else:
            other_5 = self.other_5

        amt_other_5 = self.amt_other_5

        amt_total_down = self.amt_total_down

        amt_cash_down = self.amt_cash_down

        amt_rebates = self.amt_rebates

        amt_participation = self.amt_participation

        down_other_1: None | str | Unset
        if isinstance(self.down_other_1, Unset):
            down_other_1 = UNSET
        else:
            down_other_1 = self.down_other_1

        amt_down_other_1 = self.amt_down_other_1

        amt_trade_equity = self.amt_trade_equity

        amt_trade_1_actual = self.amt_trade_1_actual

        amt_trade_1_allowance = self.amt_trade_1_allowance

        amt_trade_1_lien = self.amt_trade_1_lien

        amt_trade_2_actual = self.amt_trade_2_actual

        amt_trade_2_allowance = self.amt_trade_2_allowance

        amt_trade_2_lien = self.amt_trade_2_lien

        amt_pmt = self.amt_pmt

        amt_pmt_term = self.amt_pmt_term

        amt_pmts = self.amt_pmts

        amt_pmt_money_rate = self.amt_pmt_money_rate

        amt_buy_money_rate = self.amt_buy_money_rate

        amt_pmt_residual = self.amt_pmt_residual

        amt_hold_back = self.amt_hold_back

        amt_reserve = self.amt_reserve

        amt_incentive = self.amt_incentive

        amt_bank = self.amt_bank

        amt_msrp = self.amt_msrp

        amt_tire_credit = self.amt_tire_credit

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
        if amt_financed is not UNSET:
            field_dict["AmtFinanced"] = amt_financed
        if amt_total_price is not UNSET:
            field_dict["AmtTotalPrice"] = amt_total_price
        if amt_selling_price is not UNSET:
            field_dict["AmtSellingPrice"] = amt_selling_price
        if amt_adds is not UNSET:
            field_dict["AmtAdds"] = amt_adds
        if amt_ipos is not UNSET:
            field_dict["AmtIpos"] = amt_ipos
        if amt_price_vehicle is not UNSET:
            field_dict["AmtPriceVehicle"] = amt_price_vehicle
        if amt_prior_credit is not UNSET:
            field_dict["AmtPriorCredit"] = amt_prior_credit
        if amt_tax is not UNSET:
            field_dict["AmtTax"] = amt_tax
        if amt_luxury_tax is not UNSET:
            field_dict["AmtLuxuryTax"] = amt_luxury_tax
        if amt_excise_tax is not UNSET:
            field_dict["AmtExciseTax"] = amt_excise_tax
        if amt_service_contracts is not UNSET:
            field_dict["AmtServiceContracts"] = amt_service_contracts
        if amt_guaranteed_auto_protection is not UNSET:
            field_dict["AmtGuaranteedAutoProtection"] = amt_guaranteed_auto_protection
        if amt_credit_life_insurance is not UNSET:
            field_dict["AmtCreditLifeInsurance"] = amt_credit_life_insurance
        if amt_disability_insurance is not UNSET:
            field_dict["AmtDisabilityInsurance"] = amt_disability_insurance
        if amt_fee_dmv is not UNSET:
            field_dict["AmtFeeDMV"] = amt_fee_dmv
        if amt_fee_doc is not UNSET:
            field_dict["AmtFeeDoc"] = amt_fee_doc
        if amt_fee_doc_tax is not UNSET:
            field_dict["AmtFeeDocTax"] = amt_fee_doc_tax
        if amt_our_fee_smog is not UNSET:
            field_dict["AmtOurFeeSmog"] = amt_our_fee_smog
        if amt_our_fee_smog_tax is not UNSET:
            field_dict["AmtOurFeeSmogTax"] = amt_our_fee_smog_tax
        if amt_fee_smog is not UNSET:
            field_dict["AmtFeeSmog"] = amt_fee_smog
        if other_1 is not UNSET:
            field_dict["Other1"] = other_1
        if amt_other_1 is not UNSET:
            field_dict["AmtOther1"] = amt_other_1
        if other_2 is not UNSET:
            field_dict["Other2"] = other_2
        if amt_other_2 is not UNSET:
            field_dict["AmtOther2"] = amt_other_2
        if other_3 is not UNSET:
            field_dict["Other3"] = other_3
        if amt_other_3 is not UNSET:
            field_dict["AmtOther3"] = amt_other_3
        if other_4 is not UNSET:
            field_dict["Other4"] = other_4
        if amt_other_4 is not UNSET:
            field_dict["AmtOther4"] = amt_other_4
        if other_5 is not UNSET:
            field_dict["Other5"] = other_5
        if amt_other_5 is not UNSET:
            field_dict["AmtOther5"] = amt_other_5
        if amt_total_down is not UNSET:
            field_dict["AmtTotalDown"] = amt_total_down
        if amt_cash_down is not UNSET:
            field_dict["AmtCashDown"] = amt_cash_down
        if amt_rebates is not UNSET:
            field_dict["AmtRebates"] = amt_rebates
        if amt_participation is not UNSET:
            field_dict["AmtParticipation"] = amt_participation
        if down_other_1 is not UNSET:
            field_dict["DownOther1"] = down_other_1
        if amt_down_other_1 is not UNSET:
            field_dict["AmtDownOther1"] = amt_down_other_1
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
        if amt_pmt is not UNSET:
            field_dict["AmtPmt"] = amt_pmt
        if amt_pmt_term is not UNSET:
            field_dict["AmtPmtTerm"] = amt_pmt_term
        if amt_pmts is not UNSET:
            field_dict["AmtPmts"] = amt_pmts
        if amt_pmt_money_rate is not UNSET:
            field_dict["AmtPmtMoneyRate"] = amt_pmt_money_rate
        if amt_buy_money_rate is not UNSET:
            field_dict["AmtBuyMoneyRate"] = amt_buy_money_rate
        if amt_pmt_residual is not UNSET:
            field_dict["AmtPmtResidual"] = amt_pmt_residual
        if amt_hold_back is not UNSET:
            field_dict["AmtHoldBack"] = amt_hold_back
        if amt_reserve is not UNSET:
            field_dict["AmtReserve"] = amt_reserve
        if amt_incentive is not UNSET:
            field_dict["AmtIncentive"] = amt_incentive
        if amt_bank is not UNSET:
            field_dict["AmtBank"] = amt_bank
        if amt_msrp is not UNSET:
            field_dict["AmtMSRP"] = amt_msrp
        if amt_tire_credit is not UNSET:
            field_dict["AmtTireCredit"] = amt_tire_credit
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

        amt_financed = d.pop("AmtFinanced", UNSET)

        amt_total_price = d.pop("AmtTotalPrice", UNSET)

        amt_selling_price = d.pop("AmtSellingPrice", UNSET)

        amt_adds = d.pop("AmtAdds", UNSET)

        amt_ipos = d.pop("AmtIpos", UNSET)

        amt_price_vehicle = d.pop("AmtPriceVehicle", UNSET)

        amt_prior_credit = d.pop("AmtPriorCredit", UNSET)

        amt_tax = d.pop("AmtTax", UNSET)

        amt_luxury_tax = d.pop("AmtLuxuryTax", UNSET)

        amt_excise_tax = d.pop("AmtExciseTax", UNSET)

        amt_service_contracts = d.pop("AmtServiceContracts", UNSET)

        amt_guaranteed_auto_protection = d.pop("AmtGuaranteedAutoProtection", UNSET)

        amt_credit_life_insurance = d.pop("AmtCreditLifeInsurance", UNSET)

        amt_disability_insurance = d.pop("AmtDisabilityInsurance", UNSET)

        amt_fee_dmv = d.pop("AmtFeeDMV", UNSET)

        amt_fee_doc = d.pop("AmtFeeDoc", UNSET)

        amt_fee_doc_tax = d.pop("AmtFeeDocTax", UNSET)

        amt_our_fee_smog = d.pop("AmtOurFeeSmog", UNSET)

        amt_our_fee_smog_tax = d.pop("AmtOurFeeSmogTax", UNSET)

        amt_fee_smog = d.pop("AmtFeeSmog", UNSET)

        def _parse_other_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_1 = _parse_other_1(d.pop("Other1", UNSET))

        amt_other_1 = d.pop("AmtOther1", UNSET)

        def _parse_other_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_2 = _parse_other_2(d.pop("Other2", UNSET))

        amt_other_2 = d.pop("AmtOther2", UNSET)

        def _parse_other_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_3 = _parse_other_3(d.pop("Other3", UNSET))

        amt_other_3 = d.pop("AmtOther3", UNSET)

        def _parse_other_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_4 = _parse_other_4(d.pop("Other4", UNSET))

        amt_other_4 = d.pop("AmtOther4", UNSET)

        def _parse_other_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_5 = _parse_other_5(d.pop("Other5", UNSET))

        amt_other_5 = d.pop("AmtOther5", UNSET)

        amt_total_down = d.pop("AmtTotalDown", UNSET)

        amt_cash_down = d.pop("AmtCashDown", UNSET)

        amt_rebates = d.pop("AmtRebates", UNSET)

        amt_participation = d.pop("AmtParticipation", UNSET)

        def _parse_down_other_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        down_other_1 = _parse_down_other_1(d.pop("DownOther1", UNSET))

        amt_down_other_1 = d.pop("AmtDownOther1", UNSET)

        amt_trade_equity = d.pop("AmtTradeEquity", UNSET)

        amt_trade_1_actual = d.pop("AmtTrade1Actual", UNSET)

        amt_trade_1_allowance = d.pop("AmtTrade1Allowance", UNSET)

        amt_trade_1_lien = d.pop("AmtTrade1Lien", UNSET)

        amt_trade_2_actual = d.pop("AmtTrade2Actual", UNSET)

        amt_trade_2_allowance = d.pop("AmtTrade2Allowance", UNSET)

        amt_trade_2_lien = d.pop("AmtTrade2Lien", UNSET)

        amt_pmt = d.pop("AmtPmt", UNSET)

        amt_pmt_term = d.pop("AmtPmtTerm", UNSET)

        amt_pmts = d.pop("AmtPmts", UNSET)

        amt_pmt_money_rate = d.pop("AmtPmtMoneyRate", UNSET)

        amt_buy_money_rate = d.pop("AmtBuyMoneyRate", UNSET)

        amt_pmt_residual = d.pop("AmtPmtResidual", UNSET)

        amt_hold_back = d.pop("AmtHoldBack", UNSET)

        amt_reserve = d.pop("AmtReserve", UNSET)

        amt_incentive = d.pop("AmtIncentive", UNSET)

        amt_bank = d.pop("AmtBank", UNSET)

        amt_msrp = d.pop("AmtMSRP", UNSET)

        amt_tire_credit = d.pop("AmtTireCredit", UNSET)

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

        vhslsfin = cls(
            id=id,
            sls_id=sls_id,
            status=status,
            function_flags=function_flags,
            amt_financed=amt_financed,
            amt_total_price=amt_total_price,
            amt_selling_price=amt_selling_price,
            amt_adds=amt_adds,
            amt_ipos=amt_ipos,
            amt_price_vehicle=amt_price_vehicle,
            amt_prior_credit=amt_prior_credit,
            amt_tax=amt_tax,
            amt_luxury_tax=amt_luxury_tax,
            amt_excise_tax=amt_excise_tax,
            amt_service_contracts=amt_service_contracts,
            amt_guaranteed_auto_protection=amt_guaranteed_auto_protection,
            amt_credit_life_insurance=amt_credit_life_insurance,
            amt_disability_insurance=amt_disability_insurance,
            amt_fee_dmv=amt_fee_dmv,
            amt_fee_doc=amt_fee_doc,
            amt_fee_doc_tax=amt_fee_doc_tax,
            amt_our_fee_smog=amt_our_fee_smog,
            amt_our_fee_smog_tax=amt_our_fee_smog_tax,
            amt_fee_smog=amt_fee_smog,
            other_1=other_1,
            amt_other_1=amt_other_1,
            other_2=other_2,
            amt_other_2=amt_other_2,
            other_3=other_3,
            amt_other_3=amt_other_3,
            other_4=other_4,
            amt_other_4=amt_other_4,
            other_5=other_5,
            amt_other_5=amt_other_5,
            amt_total_down=amt_total_down,
            amt_cash_down=amt_cash_down,
            amt_rebates=amt_rebates,
            amt_participation=amt_participation,
            down_other_1=down_other_1,
            amt_down_other_1=amt_down_other_1,
            amt_trade_equity=amt_trade_equity,
            amt_trade_1_actual=amt_trade_1_actual,
            amt_trade_1_allowance=amt_trade_1_allowance,
            amt_trade_1_lien=amt_trade_1_lien,
            amt_trade_2_actual=amt_trade_2_actual,
            amt_trade_2_allowance=amt_trade_2_allowance,
            amt_trade_2_lien=amt_trade_2_lien,
            amt_pmt=amt_pmt,
            amt_pmt_term=amt_pmt_term,
            amt_pmts=amt_pmts,
            amt_pmt_money_rate=amt_pmt_money_rate,
            amt_buy_money_rate=amt_buy_money_rate,
            amt_pmt_residual=amt_pmt_residual,
            amt_hold_back=amt_hold_back,
            amt_reserve=amt_reserve,
            amt_incentive=amt_incentive,
            amt_bank=amt_bank,
            amt_msrp=amt_msrp,
            amt_tire_credit=amt_tire_credit,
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

        return vhslsfin

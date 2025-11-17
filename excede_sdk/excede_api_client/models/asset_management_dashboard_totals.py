from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AssetManagementDashboardTotals")


@_attrs_define
class AssetManagementDashboardTotals:
    market_none: int | Unset = UNSET
    market_retail: int | Unset = UNSET
    market_wholesale: int | Unset = UNSET
    market_trade: int | Unset = UNSET
    market_rent: int | Unset = UNSET
    total_fixed_assets: int | Unset = UNSET
    total_cap_cost: float | Unset = UNSET
    total_accum_depr: float | Unset = UNSET
    total_book_value: float | Unset = UNSET
    mo_depr: float | Unset = UNSET
    note_totals: float | Unset = UNSET
    mo_payment: float | Unset = UNSET
    total_note_balance: float | Unset = UNSET
    total_balloon: float | Unset = UNSET
    total_amort_expense: float | Unset = UNSET
    mo_amortization: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        market_none = self.market_none

        market_retail = self.market_retail

        market_wholesale = self.market_wholesale

        market_trade = self.market_trade

        market_rent = self.market_rent

        total_fixed_assets = self.total_fixed_assets

        total_cap_cost = self.total_cap_cost

        total_accum_depr = self.total_accum_depr

        total_book_value = self.total_book_value

        mo_depr = self.mo_depr

        note_totals = self.note_totals

        mo_payment = self.mo_payment

        total_note_balance = self.total_note_balance

        total_balloon = self.total_balloon

        total_amort_expense = self.total_amort_expense

        mo_amortization = self.mo_amortization

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if market_none is not UNSET:
            field_dict["MarketNone"] = market_none
        if market_retail is not UNSET:
            field_dict["MarketRetail"] = market_retail
        if market_wholesale is not UNSET:
            field_dict["MarketWholesale"] = market_wholesale
        if market_trade is not UNSET:
            field_dict["MarketTrade"] = market_trade
        if market_rent is not UNSET:
            field_dict["MarketRent"] = market_rent
        if total_fixed_assets is not UNSET:
            field_dict["TotalFixedAssets"] = total_fixed_assets
        if total_cap_cost is not UNSET:
            field_dict["TotalCapCost"] = total_cap_cost
        if total_accum_depr is not UNSET:
            field_dict["TotalAccumDepr"] = total_accum_depr
        if total_book_value is not UNSET:
            field_dict["TotalBookValue"] = total_book_value
        if mo_depr is not UNSET:
            field_dict["MoDepr"] = mo_depr
        if note_totals is not UNSET:
            field_dict["NoteTotals"] = note_totals
        if mo_payment is not UNSET:
            field_dict["MoPayment"] = mo_payment
        if total_note_balance is not UNSET:
            field_dict["TotalNoteBalance"] = total_note_balance
        if total_balloon is not UNSET:
            field_dict["TotalBalloon"] = total_balloon
        if total_amort_expense is not UNSET:
            field_dict["TotalAmortExpense"] = total_amort_expense
        if mo_amortization is not UNSET:
            field_dict["MoAmortization"] = mo_amortization

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        market_none = d.pop("MarketNone", UNSET)

        market_retail = d.pop("MarketRetail", UNSET)

        market_wholesale = d.pop("MarketWholesale", UNSET)

        market_trade = d.pop("MarketTrade", UNSET)

        market_rent = d.pop("MarketRent", UNSET)

        total_fixed_assets = d.pop("TotalFixedAssets", UNSET)

        total_cap_cost = d.pop("TotalCapCost", UNSET)

        total_accum_depr = d.pop("TotalAccumDepr", UNSET)

        total_book_value = d.pop("TotalBookValue", UNSET)

        mo_depr = d.pop("MoDepr", UNSET)

        note_totals = d.pop("NoteTotals", UNSET)

        mo_payment = d.pop("MoPayment", UNSET)

        total_note_balance = d.pop("TotalNoteBalance", UNSET)

        total_balloon = d.pop("TotalBalloon", UNSET)

        total_amort_expense = d.pop("TotalAmortExpense", UNSET)

        mo_amortization = d.pop("MoAmortization", UNSET)

        asset_management_dashboard_totals = cls(
            market_none=market_none,
            market_retail=market_retail,
            market_wholesale=market_wholesale,
            market_trade=market_trade,
            market_rent=market_rent,
            total_fixed_assets=total_fixed_assets,
            total_cap_cost=total_cap_cost,
            total_accum_depr=total_accum_depr,
            total_book_value=total_book_value,
            mo_depr=mo_depr,
            note_totals=note_totals,
            mo_payment=mo_payment,
            total_note_balance=total_note_balance,
            total_balloon=total_balloon,
            total_amort_expense=total_amort_expense,
            mo_amortization=mo_amortization,
        )

        return asset_management_dashboard_totals

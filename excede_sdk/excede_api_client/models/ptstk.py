from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTSTK")


@_attrs_define
class PTSTK:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    src_id: None | str | Unset = UNSET
    cla_id: None | str | Unset = UNSET
    ven_prt_id: None | str | Unset = UNSET
    ven_id: None | str | Unset = UNSET
    days_order_cycle: int | Unset = UNSET
    days_order_reserve: int | Unset = UNSET
    days_ago_sales_period: int | Unset = UNSET
    days_in_sales_period: int | Unset = UNSET
    days_to_ignore: int | Unset = UNSET
    inc_lost_sales: int | Unset = UNSET
    inc_warranty: int | Unset = UNSET
    inc_internal: int | Unset = UNSET
    inc_transfers: int | Unset = UNSET
    min_sales_year: float | Unset = UNSET
    qty_min: float | Unset = UNSET
    qty_max: float | Unset = UNSET
    count_to_watched: int | Unset = UNSET
    count_to_stocked: int | Unset = UNSET
    count_to_obsolete: int | Unset = UNSET
    days_to_watched: int | Unset = UNSET
    days_to_stocked: int | Unset = UNSET
    days_to_obsolete: int | Unset = UNSET
    days_to_delete: int | Unset = UNSET
    formula_amt_cost: None | str | Unset = UNSET
    formula_amt_cost_2: None | str | Unset = UNSET
    formula_amt_price_1: None | str | Unset = UNSET
    formula_amt_price_2: None | str | Unset = UNSET
    formula_amt_price_3: None | str | Unset = UNSET
    formula_amt_price_4: None | str | Unset = UNSET
    formula_amt_price_5: None | str | Unset = UNSET
    formula_amt_price_6: None | str | Unset = UNSET
    formula_amt_price_7: None | str | Unset = UNSET
    formula_amt_price_8: None | str | Unset = UNSET
    formula_qty: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    country_code: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        src_id: None | str | Unset
        if isinstance(self.src_id, Unset):
            src_id = UNSET
        else:
            src_id = self.src_id

        cla_id: None | str | Unset
        if isinstance(self.cla_id, Unset):
            cla_id = UNSET
        else:
            cla_id = self.cla_id

        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        ven_id: None | str | Unset
        if isinstance(self.ven_id, Unset):
            ven_id = UNSET
        else:
            ven_id = self.ven_id

        days_order_cycle = self.days_order_cycle

        days_order_reserve = self.days_order_reserve

        days_ago_sales_period = self.days_ago_sales_period

        days_in_sales_period = self.days_in_sales_period

        days_to_ignore = self.days_to_ignore

        inc_lost_sales = self.inc_lost_sales

        inc_warranty = self.inc_warranty

        inc_internal = self.inc_internal

        inc_transfers = self.inc_transfers

        min_sales_year = self.min_sales_year

        qty_min = self.qty_min

        qty_max = self.qty_max

        count_to_watched = self.count_to_watched

        count_to_stocked = self.count_to_stocked

        count_to_obsolete = self.count_to_obsolete

        days_to_watched = self.days_to_watched

        days_to_stocked = self.days_to_stocked

        days_to_obsolete = self.days_to_obsolete

        days_to_delete = self.days_to_delete

        formula_amt_cost: None | str | Unset
        if isinstance(self.formula_amt_cost, Unset):
            formula_amt_cost = UNSET
        else:
            formula_amt_cost = self.formula_amt_cost

        formula_amt_cost_2: None | str | Unset
        if isinstance(self.formula_amt_cost_2, Unset):
            formula_amt_cost_2 = UNSET
        else:
            formula_amt_cost_2 = self.formula_amt_cost_2

        formula_amt_price_1: None | str | Unset
        if isinstance(self.formula_amt_price_1, Unset):
            formula_amt_price_1 = UNSET
        else:
            formula_amt_price_1 = self.formula_amt_price_1

        formula_amt_price_2: None | str | Unset
        if isinstance(self.formula_amt_price_2, Unset):
            formula_amt_price_2 = UNSET
        else:
            formula_amt_price_2 = self.formula_amt_price_2

        formula_amt_price_3: None | str | Unset
        if isinstance(self.formula_amt_price_3, Unset):
            formula_amt_price_3 = UNSET
        else:
            formula_amt_price_3 = self.formula_amt_price_3

        formula_amt_price_4: None | str | Unset
        if isinstance(self.formula_amt_price_4, Unset):
            formula_amt_price_4 = UNSET
        else:
            formula_amt_price_4 = self.formula_amt_price_4

        formula_amt_price_5: None | str | Unset
        if isinstance(self.formula_amt_price_5, Unset):
            formula_amt_price_5 = UNSET
        else:
            formula_amt_price_5 = self.formula_amt_price_5

        formula_amt_price_6: None | str | Unset
        if isinstance(self.formula_amt_price_6, Unset):
            formula_amt_price_6 = UNSET
        else:
            formula_amt_price_6 = self.formula_amt_price_6

        formula_amt_price_7: None | str | Unset
        if isinstance(self.formula_amt_price_7, Unset):
            formula_amt_price_7 = UNSET
        else:
            formula_amt_price_7 = self.formula_amt_price_7

        formula_amt_price_8: None | str | Unset
        if isinstance(self.formula_amt_price_8, Unset):
            formula_amt_price_8 = UNSET
        else:
            formula_amt_price_8 = self.formula_amt_price_8

        formula_qty: None | str | Unset
        if isinstance(self.formula_qty, Unset):
            formula_qty = UNSET
        else:
            formula_qty = self.formula_qty

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        country_code = self.country_code

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if src_id is not UNSET:
            field_dict["SrcId"] = src_id
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
        if ven_id is not UNSET:
            field_dict["VenId"] = ven_id
        if days_order_cycle is not UNSET:
            field_dict["DaysOrderCycle"] = days_order_cycle
        if days_order_reserve is not UNSET:
            field_dict["DaysOrderReserve"] = days_order_reserve
        if days_ago_sales_period is not UNSET:
            field_dict["DaysAgoSalesPeriod"] = days_ago_sales_period
        if days_in_sales_period is not UNSET:
            field_dict["DaysInSalesPeriod"] = days_in_sales_period
        if days_to_ignore is not UNSET:
            field_dict["DaysToIgnore"] = days_to_ignore
        if inc_lost_sales is not UNSET:
            field_dict["IncLostSales"] = inc_lost_sales
        if inc_warranty is not UNSET:
            field_dict["IncWarranty"] = inc_warranty
        if inc_internal is not UNSET:
            field_dict["IncInternal"] = inc_internal
        if inc_transfers is not UNSET:
            field_dict["IncTransfers"] = inc_transfers
        if min_sales_year is not UNSET:
            field_dict["MinSalesYear"] = min_sales_year
        if qty_min is not UNSET:
            field_dict["QtyMin"] = qty_min
        if qty_max is not UNSET:
            field_dict["QtyMax"] = qty_max
        if count_to_watched is not UNSET:
            field_dict["CountToWatched"] = count_to_watched
        if count_to_stocked is not UNSET:
            field_dict["CountToStocked"] = count_to_stocked
        if count_to_obsolete is not UNSET:
            field_dict["CountToObsolete"] = count_to_obsolete
        if days_to_watched is not UNSET:
            field_dict["DaysToWatched"] = days_to_watched
        if days_to_stocked is not UNSET:
            field_dict["DaysToStocked"] = days_to_stocked
        if days_to_obsolete is not UNSET:
            field_dict["DaysToObsolete"] = days_to_obsolete
        if days_to_delete is not UNSET:
            field_dict["DaysToDelete"] = days_to_delete
        if formula_amt_cost is not UNSET:
            field_dict["FormulaAmtCost"] = formula_amt_cost
        if formula_amt_cost_2 is not UNSET:
            field_dict["FormulaAmtCost2"] = formula_amt_cost_2
        if formula_amt_price_1 is not UNSET:
            field_dict["FormulaAmtPrice1"] = formula_amt_price_1
        if formula_amt_price_2 is not UNSET:
            field_dict["FormulaAmtPrice2"] = formula_amt_price_2
        if formula_amt_price_3 is not UNSET:
            field_dict["FormulaAmtPrice3"] = formula_amt_price_3
        if formula_amt_price_4 is not UNSET:
            field_dict["FormulaAmtPrice4"] = formula_amt_price_4
        if formula_amt_price_5 is not UNSET:
            field_dict["FormulaAmtPrice5"] = formula_amt_price_5
        if formula_amt_price_6 is not UNSET:
            field_dict["FormulaAmtPrice6"] = formula_amt_price_6
        if formula_amt_price_7 is not UNSET:
            field_dict["FormulaAmtPrice7"] = formula_amt_price_7
        if formula_amt_price_8 is not UNSET:
            field_dict["FormulaAmtPrice8"] = formula_amt_price_8
        if formula_qty is not UNSET:
            field_dict["FormulaQty"] = formula_qty
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if country_code is not UNSET:
            field_dict["CountryCode"] = country_code
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_src_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        src_id = _parse_src_id(d.pop("SrcId", UNSET))

        def _parse_cla_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cla_id = _parse_cla_id(d.pop("ClaId", UNSET))

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        def _parse_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id = _parse_ven_id(d.pop("VenId", UNSET))

        days_order_cycle = d.pop("DaysOrderCycle", UNSET)

        days_order_reserve = d.pop("DaysOrderReserve", UNSET)

        days_ago_sales_period = d.pop("DaysAgoSalesPeriod", UNSET)

        days_in_sales_period = d.pop("DaysInSalesPeriod", UNSET)

        days_to_ignore = d.pop("DaysToIgnore", UNSET)

        inc_lost_sales = d.pop("IncLostSales", UNSET)

        inc_warranty = d.pop("IncWarranty", UNSET)

        inc_internal = d.pop("IncInternal", UNSET)

        inc_transfers = d.pop("IncTransfers", UNSET)

        min_sales_year = d.pop("MinSalesYear", UNSET)

        qty_min = d.pop("QtyMin", UNSET)

        qty_max = d.pop("QtyMax", UNSET)

        count_to_watched = d.pop("CountToWatched", UNSET)

        count_to_stocked = d.pop("CountToStocked", UNSET)

        count_to_obsolete = d.pop("CountToObsolete", UNSET)

        days_to_watched = d.pop("DaysToWatched", UNSET)

        days_to_stocked = d.pop("DaysToStocked", UNSET)

        days_to_obsolete = d.pop("DaysToObsolete", UNSET)

        days_to_delete = d.pop("DaysToDelete", UNSET)

        def _parse_formula_amt_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_cost = _parse_formula_amt_cost(d.pop("FormulaAmtCost", UNSET))

        def _parse_formula_amt_cost_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_cost_2 = _parse_formula_amt_cost_2(d.pop("FormulaAmtCost2", UNSET))

        def _parse_formula_amt_price_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_price_1 = _parse_formula_amt_price_1(d.pop("FormulaAmtPrice1", UNSET))

        def _parse_formula_amt_price_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_price_2 = _parse_formula_amt_price_2(d.pop("FormulaAmtPrice2", UNSET))

        def _parse_formula_amt_price_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_price_3 = _parse_formula_amt_price_3(d.pop("FormulaAmtPrice3", UNSET))

        def _parse_formula_amt_price_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_price_4 = _parse_formula_amt_price_4(d.pop("FormulaAmtPrice4", UNSET))

        def _parse_formula_amt_price_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_price_5 = _parse_formula_amt_price_5(d.pop("FormulaAmtPrice5", UNSET))

        def _parse_formula_amt_price_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_price_6 = _parse_formula_amt_price_6(d.pop("FormulaAmtPrice6", UNSET))

        def _parse_formula_amt_price_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_price_7 = _parse_formula_amt_price_7(d.pop("FormulaAmtPrice7", UNSET))

        def _parse_formula_amt_price_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_amt_price_8 = _parse_formula_amt_price_8(d.pop("FormulaAmtPrice8", UNSET))

        def _parse_formula_qty(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_qty = _parse_formula_qty(d.pop("FormulaQty", UNSET))

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        country_code = d.pop("CountryCode", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptstk = cls(
            id=id,
            brn_id=brn_id,
            src_id=src_id,
            cla_id=cla_id,
            ven_prt_id=ven_prt_id,
            ven_id=ven_id,
            days_order_cycle=days_order_cycle,
            days_order_reserve=days_order_reserve,
            days_ago_sales_period=days_ago_sales_period,
            days_in_sales_period=days_in_sales_period,
            days_to_ignore=days_to_ignore,
            inc_lost_sales=inc_lost_sales,
            inc_warranty=inc_warranty,
            inc_internal=inc_internal,
            inc_transfers=inc_transfers,
            min_sales_year=min_sales_year,
            qty_min=qty_min,
            qty_max=qty_max,
            count_to_watched=count_to_watched,
            count_to_stocked=count_to_stocked,
            count_to_obsolete=count_to_obsolete,
            days_to_watched=days_to_watched,
            days_to_stocked=days_to_stocked,
            days_to_obsolete=days_to_obsolete,
            days_to_delete=days_to_delete,
            formula_amt_cost=formula_amt_cost,
            formula_amt_cost_2=formula_amt_cost_2,
            formula_amt_price_1=formula_amt_price_1,
            formula_amt_price_2=formula_amt_price_2,
            formula_amt_price_3=formula_amt_price_3,
            formula_amt_price_4=formula_amt_price_4,
            formula_amt_price_5=formula_amt_price_5,
            formula_amt_price_6=formula_amt_price_6,
            formula_amt_price_7=formula_amt_price_7,
            formula_amt_price_8=formula_amt_price_8,
            formula_qty=formula_qty,
            date_update=date_update,
            country_code=country_code,
            ts=ts,
        )

        return ptstk

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTPRT")


@_attrs_define
class PTPRT:
    id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    src_id: None | str | Unset = UNSET
    ven_prt_id: None | str | Unset = UNSET
    typ: int | Unset = UNSET
    stock_ctl: int | Unset = UNSET
    des: None | str | Unset = UNSET
    cla_id: None | str | Unset = UNSET
    bin_id_1: None | str | Unset = UNSET
    bin_id_2: None | str | Unset = UNSET
    bin_id_3: None | str | Unset = UNSET
    bin_id_4: None | str | Unset = UNSET
    amt_cost_avg: float | Unset = UNSET
    amt_cost_src: float | Unset = UNSET
    amt_cost_src_2: float | Unset = UNSET
    amt_price_1: float | Unset = UNSET
    amt_price_2: float | Unset = UNSET
    amt_price_3: float | Unset = UNSET
    amt_price_4: float | Unset = UNSET
    amt_price_5: float | Unset = UNSET
    amt_price_6: float | Unset = UNSET
    amt_price_7: float | Unset = UNSET
    amt_price_8: float | Unset = UNSET
    auto_min_max: int | Unset = UNSET
    qty_max: float | Unset = UNSET
    qty_min: float | Unset = UNSET
    qty_oh: float | Unset = UNSET
    qty_oo: float | Unset = UNSET
    qty_ot: float | Unset = UNSET
    ven_id: None | str | Unset = UNSET
    order_pkg_mul: int | Unset = UNSET
    order_pkg_min: int | Unset = UNSET
    stock_order_ratio: float | Unset = UNSET
    qty_supply: float | Unset = UNSET
    qty_reserve: float | Unset = UNSET
    avg_sales_day: float | Unset = UNSET
    sale_pkg_mul: int | Unset = UNSET
    count_freq_days: int | Unset = UNSET
    date_sale: datetime.datetime | Unset = UNSET
    date_order: datetime.datetime | Unset = UNSET
    date_count: datetime.datetime | Unset = UNSET
    date_level: datetime.datetime | Unset = UNSET
    date_tape: datetime.datetime | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    not_id: int | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    mdi_ord_opt: None | str | Unset = UNSET
    full_bin: int | Unset = UNSET
    job_qty: int | Unset = UNSET
    prt_misc_1: None | str | Unset = UNSET
    prt_misc_2: None | str | Unset = UNSET
    prt_misc_3: None | str | Unset = UNSET
    prt_misc_4: None | str | Unset = UNSET
    prt_misc_5: None | str | Unset = UNSET
    prt_misc_6: None | str | Unset = UNSET
    prt_misc_7: None | str | Unset = UNSET
    prt_misc_8: None | str | Unset = UNSET
    prt_misc_9: None | str | Unset = UNSET
    prt_misc_10: None | str | Unset = UNSET
    prt_misc_11: None | str | Unset = UNSET
    prt_misc_12: None | str | Unset = UNSET
    prt_misc_13: None | str | Unset = UNSET
    prt_misc_14: None | str | Unset = UNSET
    prt_misc_15: None | str | Unset = UNSET
    prt_misc_16: None | str | Unset = UNSET
    prt_misc_17: None | str | Unset = UNSET
    prt_misc_18: None | str | Unset = UNSET
    prt_misc_19: None | str | Unset = UNSET
    prt_misc_20: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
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

        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        typ = self.typ

        stock_ctl = self.stock_ctl

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        cla_id: None | str | Unset
        if isinstance(self.cla_id, Unset):
            cla_id = UNSET
        else:
            cla_id = self.cla_id

        bin_id_1: None | str | Unset
        if isinstance(self.bin_id_1, Unset):
            bin_id_1 = UNSET
        else:
            bin_id_1 = self.bin_id_1

        bin_id_2: None | str | Unset
        if isinstance(self.bin_id_2, Unset):
            bin_id_2 = UNSET
        else:
            bin_id_2 = self.bin_id_2

        bin_id_3: None | str | Unset
        if isinstance(self.bin_id_3, Unset):
            bin_id_3 = UNSET
        else:
            bin_id_3 = self.bin_id_3

        bin_id_4: None | str | Unset
        if isinstance(self.bin_id_4, Unset):
            bin_id_4 = UNSET
        else:
            bin_id_4 = self.bin_id_4

        amt_cost_avg = self.amt_cost_avg

        amt_cost_src = self.amt_cost_src

        amt_cost_src_2 = self.amt_cost_src_2

        amt_price_1 = self.amt_price_1

        amt_price_2 = self.amt_price_2

        amt_price_3 = self.amt_price_3

        amt_price_4 = self.amt_price_4

        amt_price_5 = self.amt_price_5

        amt_price_6 = self.amt_price_6

        amt_price_7 = self.amt_price_7

        amt_price_8 = self.amt_price_8

        auto_min_max = self.auto_min_max

        qty_max = self.qty_max

        qty_min = self.qty_min

        qty_oh = self.qty_oh

        qty_oo = self.qty_oo

        qty_ot = self.qty_ot

        ven_id: None | str | Unset
        if isinstance(self.ven_id, Unset):
            ven_id = UNSET
        else:
            ven_id = self.ven_id

        order_pkg_mul = self.order_pkg_mul

        order_pkg_min = self.order_pkg_min

        stock_order_ratio = self.stock_order_ratio

        qty_supply = self.qty_supply

        qty_reserve = self.qty_reserve

        avg_sales_day = self.avg_sales_day

        sale_pkg_mul = self.sale_pkg_mul

        count_freq_days = self.count_freq_days

        date_sale: str | Unset = UNSET
        if not isinstance(self.date_sale, Unset):
            date_sale = self.date_sale.isoformat()

        date_order: str | Unset = UNSET
        if not isinstance(self.date_order, Unset):
            date_order = self.date_order.isoformat()

        date_count: str | Unset = UNSET
        if not isinstance(self.date_count, Unset):
            date_count = self.date_count.isoformat()

        date_level: str | Unset = UNSET
        if not isinstance(self.date_level, Unset):
            date_level = self.date_level.isoformat()

        date_tape: str | Unset = UNSET
        if not isinstance(self.date_tape, Unset):
            date_tape = self.date_tape.isoformat()

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        not_id = self.not_id

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        mdi_ord_opt: None | str | Unset
        if isinstance(self.mdi_ord_opt, Unset):
            mdi_ord_opt = UNSET
        else:
            mdi_ord_opt = self.mdi_ord_opt

        full_bin = self.full_bin

        job_qty = self.job_qty

        prt_misc_1: None | str | Unset
        if isinstance(self.prt_misc_1, Unset):
            prt_misc_1 = UNSET
        else:
            prt_misc_1 = self.prt_misc_1

        prt_misc_2: None | str | Unset
        if isinstance(self.prt_misc_2, Unset):
            prt_misc_2 = UNSET
        else:
            prt_misc_2 = self.prt_misc_2

        prt_misc_3: None | str | Unset
        if isinstance(self.prt_misc_3, Unset):
            prt_misc_3 = UNSET
        else:
            prt_misc_3 = self.prt_misc_3

        prt_misc_4: None | str | Unset
        if isinstance(self.prt_misc_4, Unset):
            prt_misc_4 = UNSET
        else:
            prt_misc_4 = self.prt_misc_4

        prt_misc_5: None | str | Unset
        if isinstance(self.prt_misc_5, Unset):
            prt_misc_5 = UNSET
        else:
            prt_misc_5 = self.prt_misc_5

        prt_misc_6: None | str | Unset
        if isinstance(self.prt_misc_6, Unset):
            prt_misc_6 = UNSET
        else:
            prt_misc_6 = self.prt_misc_6

        prt_misc_7: None | str | Unset
        if isinstance(self.prt_misc_7, Unset):
            prt_misc_7 = UNSET
        else:
            prt_misc_7 = self.prt_misc_7

        prt_misc_8: None | str | Unset
        if isinstance(self.prt_misc_8, Unset):
            prt_misc_8 = UNSET
        else:
            prt_misc_8 = self.prt_misc_8

        prt_misc_9: None | str | Unset
        if isinstance(self.prt_misc_9, Unset):
            prt_misc_9 = UNSET
        else:
            prt_misc_9 = self.prt_misc_9

        prt_misc_10: None | str | Unset
        if isinstance(self.prt_misc_10, Unset):
            prt_misc_10 = UNSET
        else:
            prt_misc_10 = self.prt_misc_10

        prt_misc_11: None | str | Unset
        if isinstance(self.prt_misc_11, Unset):
            prt_misc_11 = UNSET
        else:
            prt_misc_11 = self.prt_misc_11

        prt_misc_12: None | str | Unset
        if isinstance(self.prt_misc_12, Unset):
            prt_misc_12 = UNSET
        else:
            prt_misc_12 = self.prt_misc_12

        prt_misc_13: None | str | Unset
        if isinstance(self.prt_misc_13, Unset):
            prt_misc_13 = UNSET
        else:
            prt_misc_13 = self.prt_misc_13

        prt_misc_14: None | str | Unset
        if isinstance(self.prt_misc_14, Unset):
            prt_misc_14 = UNSET
        else:
            prt_misc_14 = self.prt_misc_14

        prt_misc_15: None | str | Unset
        if isinstance(self.prt_misc_15, Unset):
            prt_misc_15 = UNSET
        else:
            prt_misc_15 = self.prt_misc_15

        prt_misc_16: None | str | Unset
        if isinstance(self.prt_misc_16, Unset):
            prt_misc_16 = UNSET
        else:
            prt_misc_16 = self.prt_misc_16

        prt_misc_17: None | str | Unset
        if isinstance(self.prt_misc_17, Unset):
            prt_misc_17 = UNSET
        else:
            prt_misc_17 = self.prt_misc_17

        prt_misc_18: None | str | Unset
        if isinstance(self.prt_misc_18, Unset):
            prt_misc_18 = UNSET
        else:
            prt_misc_18 = self.prt_misc_18

        prt_misc_19: None | str | Unset
        if isinstance(self.prt_misc_19, Unset):
            prt_misc_19 = UNSET
        else:
            prt_misc_19 = self.prt_misc_19

        prt_misc_20: None | str | Unset
        if isinstance(self.prt_misc_20, Unset):
            prt_misc_20 = UNSET
        else:
            prt_misc_20 = self.prt_misc_20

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
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if stock_ctl is not UNSET:
            field_dict["StockCtl"] = stock_ctl
        if des is not UNSET:
            field_dict["Des"] = des
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if bin_id_1 is not UNSET:
            field_dict["BinId1"] = bin_id_1
        if bin_id_2 is not UNSET:
            field_dict["BinId2"] = bin_id_2
        if bin_id_3 is not UNSET:
            field_dict["BinId3"] = bin_id_3
        if bin_id_4 is not UNSET:
            field_dict["BinId4"] = bin_id_4
        if amt_cost_avg is not UNSET:
            field_dict["AmtCostAvg"] = amt_cost_avg
        if amt_cost_src is not UNSET:
            field_dict["AmtCostSrc"] = amt_cost_src
        if amt_cost_src_2 is not UNSET:
            field_dict["AmtCostSrc2"] = amt_cost_src_2
        if amt_price_1 is not UNSET:
            field_dict["AmtPrice1"] = amt_price_1
        if amt_price_2 is not UNSET:
            field_dict["AmtPrice2"] = amt_price_2
        if amt_price_3 is not UNSET:
            field_dict["AmtPrice3"] = amt_price_3
        if amt_price_4 is not UNSET:
            field_dict["AmtPrice4"] = amt_price_4
        if amt_price_5 is not UNSET:
            field_dict["AmtPrice5"] = amt_price_5
        if amt_price_6 is not UNSET:
            field_dict["AmtPrice6"] = amt_price_6
        if amt_price_7 is not UNSET:
            field_dict["AmtPrice7"] = amt_price_7
        if amt_price_8 is not UNSET:
            field_dict["AmtPrice8"] = amt_price_8
        if auto_min_max is not UNSET:
            field_dict["AutoMinMax"] = auto_min_max
        if qty_max is not UNSET:
            field_dict["QtyMax"] = qty_max
        if qty_min is not UNSET:
            field_dict["QtyMin"] = qty_min
        if qty_oh is not UNSET:
            field_dict["QtyOH"] = qty_oh
        if qty_oo is not UNSET:
            field_dict["QtyOO"] = qty_oo
        if qty_ot is not UNSET:
            field_dict["QtyOT"] = qty_ot
        if ven_id is not UNSET:
            field_dict["VenId"] = ven_id
        if order_pkg_mul is not UNSET:
            field_dict["OrderPkgMul"] = order_pkg_mul
        if order_pkg_min is not UNSET:
            field_dict["OrderPkgMin"] = order_pkg_min
        if stock_order_ratio is not UNSET:
            field_dict["StockOrderRatio"] = stock_order_ratio
        if qty_supply is not UNSET:
            field_dict["QtySupply"] = qty_supply
        if qty_reserve is not UNSET:
            field_dict["QtyReserve"] = qty_reserve
        if avg_sales_day is not UNSET:
            field_dict["AvgSalesDay"] = avg_sales_day
        if sale_pkg_mul is not UNSET:
            field_dict["SalePkgMul"] = sale_pkg_mul
        if count_freq_days is not UNSET:
            field_dict["CountFreqDays"] = count_freq_days
        if date_sale is not UNSET:
            field_dict["DateSale"] = date_sale
        if date_order is not UNSET:
            field_dict["DateOrder"] = date_order
        if date_count is not UNSET:
            field_dict["DateCount"] = date_count
        if date_level is not UNSET:
            field_dict["DateLevel"] = date_level
        if date_tape is not UNSET:
            field_dict["DateTape"] = date_tape
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if not_id is not UNSET:
            field_dict["NotId"] = not_id
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if mdi_ord_opt is not UNSET:
            field_dict["MdiOrdOpt"] = mdi_ord_opt
        if full_bin is not UNSET:
            field_dict["FullBin"] = full_bin
        if job_qty is not UNSET:
            field_dict["JobQty"] = job_qty
        if prt_misc_1 is not UNSET:
            field_dict["PrtMisc1"] = prt_misc_1
        if prt_misc_2 is not UNSET:
            field_dict["PrtMisc2"] = prt_misc_2
        if prt_misc_3 is not UNSET:
            field_dict["PrtMisc3"] = prt_misc_3
        if prt_misc_4 is not UNSET:
            field_dict["PrtMisc4"] = prt_misc_4
        if prt_misc_5 is not UNSET:
            field_dict["PrtMisc5"] = prt_misc_5
        if prt_misc_6 is not UNSET:
            field_dict["PrtMisc6"] = prt_misc_6
        if prt_misc_7 is not UNSET:
            field_dict["PrtMisc7"] = prt_misc_7
        if prt_misc_8 is not UNSET:
            field_dict["PrtMisc8"] = prt_misc_8
        if prt_misc_9 is not UNSET:
            field_dict["PrtMisc9"] = prt_misc_9
        if prt_misc_10 is not UNSET:
            field_dict["PrtMisc10"] = prt_misc_10
        if prt_misc_11 is not UNSET:
            field_dict["PrtMisc11"] = prt_misc_11
        if prt_misc_12 is not UNSET:
            field_dict["PrtMisc12"] = prt_misc_12
        if prt_misc_13 is not UNSET:
            field_dict["PrtMisc13"] = prt_misc_13
        if prt_misc_14 is not UNSET:
            field_dict["PrtMisc14"] = prt_misc_14
        if prt_misc_15 is not UNSET:
            field_dict["PrtMisc15"] = prt_misc_15
        if prt_misc_16 is not UNSET:
            field_dict["PrtMisc16"] = prt_misc_16
        if prt_misc_17 is not UNSET:
            field_dict["PrtMisc17"] = prt_misc_17
        if prt_misc_18 is not UNSET:
            field_dict["PrtMisc18"] = prt_misc_18
        if prt_misc_19 is not UNSET:
            field_dict["PrtMisc19"] = prt_misc_19
        if prt_misc_20 is not UNSET:
            field_dict["PrtMisc20"] = prt_misc_20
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

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        typ = d.pop("Typ", UNSET)

        stock_ctl = d.pop("StockCtl", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_cla_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cla_id = _parse_cla_id(d.pop("ClaId", UNSET))

        def _parse_bin_id_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_1 = _parse_bin_id_1(d.pop("BinId1", UNSET))

        def _parse_bin_id_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_2 = _parse_bin_id_2(d.pop("BinId2", UNSET))

        def _parse_bin_id_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_3 = _parse_bin_id_3(d.pop("BinId3", UNSET))

        def _parse_bin_id_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_4 = _parse_bin_id_4(d.pop("BinId4", UNSET))

        amt_cost_avg = d.pop("AmtCostAvg", UNSET)

        amt_cost_src = d.pop("AmtCostSrc", UNSET)

        amt_cost_src_2 = d.pop("AmtCostSrc2", UNSET)

        amt_price_1 = d.pop("AmtPrice1", UNSET)

        amt_price_2 = d.pop("AmtPrice2", UNSET)

        amt_price_3 = d.pop("AmtPrice3", UNSET)

        amt_price_4 = d.pop("AmtPrice4", UNSET)

        amt_price_5 = d.pop("AmtPrice5", UNSET)

        amt_price_6 = d.pop("AmtPrice6", UNSET)

        amt_price_7 = d.pop("AmtPrice7", UNSET)

        amt_price_8 = d.pop("AmtPrice8", UNSET)

        auto_min_max = d.pop("AutoMinMax", UNSET)

        qty_max = d.pop("QtyMax", UNSET)

        qty_min = d.pop("QtyMin", UNSET)

        qty_oh = d.pop("QtyOH", UNSET)

        qty_oo = d.pop("QtyOO", UNSET)

        qty_ot = d.pop("QtyOT", UNSET)

        def _parse_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id = _parse_ven_id(d.pop("VenId", UNSET))

        order_pkg_mul = d.pop("OrderPkgMul", UNSET)

        order_pkg_min = d.pop("OrderPkgMin", UNSET)

        stock_order_ratio = d.pop("StockOrderRatio", UNSET)

        qty_supply = d.pop("QtySupply", UNSET)

        qty_reserve = d.pop("QtyReserve", UNSET)

        avg_sales_day = d.pop("AvgSalesDay", UNSET)

        sale_pkg_mul = d.pop("SalePkgMul", UNSET)

        count_freq_days = d.pop("CountFreqDays", UNSET)

        _date_sale = d.pop("DateSale", UNSET)
        date_sale: datetime.datetime | Unset
        if isinstance(_date_sale, Unset):
            date_sale = UNSET
        else:
            date_sale = isoparse(_date_sale)

        _date_order = d.pop("DateOrder", UNSET)
        date_order: datetime.datetime | Unset
        if isinstance(_date_order, Unset):
            date_order = UNSET
        else:
            date_order = isoparse(_date_order)

        _date_count = d.pop("DateCount", UNSET)
        date_count: datetime.datetime | Unset
        if isinstance(_date_count, Unset):
            date_count = UNSET
        else:
            date_count = isoparse(_date_count)

        _date_level = d.pop("DateLevel", UNSET)
        date_level: datetime.datetime | Unset
        if isinstance(_date_level, Unset):
            date_level = UNSET
        else:
            date_level = isoparse(_date_level)

        _date_tape = d.pop("DateTape", UNSET)
        date_tape: datetime.datetime | Unset
        if isinstance(_date_tape, Unset):
            date_tape = UNSET
        else:
            date_tape = isoparse(_date_tape)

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

        not_id = d.pop("NotId", UNSET)

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        def _parse_mdi_ord_opt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mdi_ord_opt = _parse_mdi_ord_opt(d.pop("MdiOrdOpt", UNSET))

        full_bin = d.pop("FullBin", UNSET)

        job_qty = d.pop("JobQty", UNSET)

        def _parse_prt_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_1 = _parse_prt_misc_1(d.pop("PrtMisc1", UNSET))

        def _parse_prt_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_2 = _parse_prt_misc_2(d.pop("PrtMisc2", UNSET))

        def _parse_prt_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_3 = _parse_prt_misc_3(d.pop("PrtMisc3", UNSET))

        def _parse_prt_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_4 = _parse_prt_misc_4(d.pop("PrtMisc4", UNSET))

        def _parse_prt_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_5 = _parse_prt_misc_5(d.pop("PrtMisc5", UNSET))

        def _parse_prt_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_6 = _parse_prt_misc_6(d.pop("PrtMisc6", UNSET))

        def _parse_prt_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_7 = _parse_prt_misc_7(d.pop("PrtMisc7", UNSET))

        def _parse_prt_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_8 = _parse_prt_misc_8(d.pop("PrtMisc8", UNSET))

        def _parse_prt_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_9 = _parse_prt_misc_9(d.pop("PrtMisc9", UNSET))

        def _parse_prt_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_10 = _parse_prt_misc_10(d.pop("PrtMisc10", UNSET))

        def _parse_prt_misc_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_11 = _parse_prt_misc_11(d.pop("PrtMisc11", UNSET))

        def _parse_prt_misc_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_12 = _parse_prt_misc_12(d.pop("PrtMisc12", UNSET))

        def _parse_prt_misc_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_13 = _parse_prt_misc_13(d.pop("PrtMisc13", UNSET))

        def _parse_prt_misc_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_14 = _parse_prt_misc_14(d.pop("PrtMisc14", UNSET))

        def _parse_prt_misc_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_15 = _parse_prt_misc_15(d.pop("PrtMisc15", UNSET))

        def _parse_prt_misc_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_16 = _parse_prt_misc_16(d.pop("PrtMisc16", UNSET))

        def _parse_prt_misc_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_17 = _parse_prt_misc_17(d.pop("PrtMisc17", UNSET))

        def _parse_prt_misc_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_18 = _parse_prt_misc_18(d.pop("PrtMisc18", UNSET))

        def _parse_prt_misc_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_19 = _parse_prt_misc_19(d.pop("PrtMisc19", UNSET))

        def _parse_prt_misc_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_20 = _parse_prt_misc_20(d.pop("PrtMisc20", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptprt = cls(
            id=id,
            brn_id=brn_id,
            src_id=src_id,
            ven_prt_id=ven_prt_id,
            typ=typ,
            stock_ctl=stock_ctl,
            des=des,
            cla_id=cla_id,
            bin_id_1=bin_id_1,
            bin_id_2=bin_id_2,
            bin_id_3=bin_id_3,
            bin_id_4=bin_id_4,
            amt_cost_avg=amt_cost_avg,
            amt_cost_src=amt_cost_src,
            amt_cost_src_2=amt_cost_src_2,
            amt_price_1=amt_price_1,
            amt_price_2=amt_price_2,
            amt_price_3=amt_price_3,
            amt_price_4=amt_price_4,
            amt_price_5=amt_price_5,
            amt_price_6=amt_price_6,
            amt_price_7=amt_price_7,
            amt_price_8=amt_price_8,
            auto_min_max=auto_min_max,
            qty_max=qty_max,
            qty_min=qty_min,
            qty_oh=qty_oh,
            qty_oo=qty_oo,
            qty_ot=qty_ot,
            ven_id=ven_id,
            order_pkg_mul=order_pkg_mul,
            order_pkg_min=order_pkg_min,
            stock_order_ratio=stock_order_ratio,
            qty_supply=qty_supply,
            qty_reserve=qty_reserve,
            avg_sales_day=avg_sales_day,
            sale_pkg_mul=sale_pkg_mul,
            count_freq_days=count_freq_days,
            date_sale=date_sale,
            date_order=date_order,
            date_count=date_count,
            date_level=date_level,
            date_tape=date_tape,
            date_create=date_create,
            date_update=date_update,
            not_id=not_id,
            tax_id=tax_id,
            mdi_ord_opt=mdi_ord_opt,
            full_bin=full_bin,
            job_qty=job_qty,
            prt_misc_1=prt_misc_1,
            prt_misc_2=prt_misc_2,
            prt_misc_3=prt_misc_3,
            prt_misc_4=prt_misc_4,
            prt_misc_5=prt_misc_5,
            prt_misc_6=prt_misc_6,
            prt_misc_7=prt_misc_7,
            prt_misc_8=prt_misc_8,
            prt_misc_9=prt_misc_9,
            prt_misc_10=prt_misc_10,
            prt_misc_11=prt_misc_11,
            prt_misc_12=prt_misc_12,
            prt_misc_13=prt_misc_13,
            prt_misc_14=prt_misc_14,
            prt_misc_15=prt_misc_15,
            prt_misc_16=prt_misc_16,
            prt_misc_17=prt_misc_17,
            prt_misc_18=prt_misc_18,
            prt_misc_19=prt_misc_19,
            prt_misc_20=prt_misc_20,
            ts=ts,
        )

        return ptprt

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIPTQTESELBULK")


@_attrs_define
class PSAPIPTQTESELBULK:
    pt_itm: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    des: None | str | Unset = UNSET
    bin_id_1: None | str | Unset = UNSET
    bin_id_2: None | str | Unset = UNSET
    bin_id_3: None | str | Unset = UNSET
    bin_id_4: None | str | Unset = UNSET
    amt_cost: float | Unset = UNSET
    amt_cost_src: float | None | Unset = UNSET
    pkg_mul: float | Unset = UNSET
    cla_id: None | str | Unset = UNSET
    ven_name: None | str | Unset = UNSET
    stock_ctl: int | Unset = UNSET
    qty_oh: float | Unset = UNSET
    qty_ohs: float | Unset = UNSET
    qty_ohb: float | Unset = UNSET
    qty_oo: float | Unset = UNSET
    qty_ot: float | Unset = UNSET
    qty: float | Unset = UNSET
    pri_id: None | str | Unset = UNSET
    amt_price: float | Unset = UNSET
    amt_price_1: float | Unset = UNSET
    amt_price_default: float | Unset = UNSET
    amt_core: float | Unset = UNSET
    amt_extended: float | Unset = UNSET
    typ: int | Unset = UNSET
    amt_price_suggest: float | Unset = UNSET
    amt_price_sv: float | Unset = UNSET
    amt_price_suggest_sv: float | Unset = UNSET
    has_sub: bool | Unset = UNSET
    has_dup: bool | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    tax_rate: float | Unset = UNSET
    reb_ref: None | str | Unset = UNSET
    amt_rebate_pt: float | Unset = UNSET
    amt_rebate_sv: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        pt_itm: None | str | Unset
        if isinstance(self.pt_itm, Unset):
            pt_itm = UNSET
        else:
            pt_itm = self.pt_itm

        itm_typ = self.itm_typ

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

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

        amt_cost = self.amt_cost

        amt_cost_src: float | None | Unset
        if isinstance(self.amt_cost_src, Unset):
            amt_cost_src = UNSET
        else:
            amt_cost_src = self.amt_cost_src

        pkg_mul = self.pkg_mul

        cla_id: None | str | Unset
        if isinstance(self.cla_id, Unset):
            cla_id = UNSET
        else:
            cla_id = self.cla_id

        ven_name: None | str | Unset
        if isinstance(self.ven_name, Unset):
            ven_name = UNSET
        else:
            ven_name = self.ven_name

        stock_ctl = self.stock_ctl

        qty_oh = self.qty_oh

        qty_ohs = self.qty_ohs

        qty_ohb = self.qty_ohb

        qty_oo = self.qty_oo

        qty_ot = self.qty_ot

        qty = self.qty

        pri_id: None | str | Unset
        if isinstance(self.pri_id, Unset):
            pri_id = UNSET
        else:
            pri_id = self.pri_id

        amt_price = self.amt_price

        amt_price_1 = self.amt_price_1

        amt_price_default = self.amt_price_default

        amt_core = self.amt_core

        amt_extended = self.amt_extended

        typ = self.typ

        amt_price_suggest = self.amt_price_suggest

        amt_price_sv = self.amt_price_sv

        amt_price_suggest_sv = self.amt_price_suggest_sv

        has_sub = self.has_sub

        has_dup = self.has_dup

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        tax_rate = self.tax_rate

        reb_ref: None | str | Unset
        if isinstance(self.reb_ref, Unset):
            reb_ref = UNSET
        else:
            reb_ref = self.reb_ref

        amt_rebate_pt = self.amt_rebate_pt

        amt_rebate_sv = self.amt_rebate_sv

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if pt_itm is not UNSET:
            field_dict["PtItm"] = pt_itm
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if des is not UNSET:
            field_dict["Des"] = des
        if bin_id_1 is not UNSET:
            field_dict["BinId1"] = bin_id_1
        if bin_id_2 is not UNSET:
            field_dict["BinId2"] = bin_id_2
        if bin_id_3 is not UNSET:
            field_dict["BinId3"] = bin_id_3
        if bin_id_4 is not UNSET:
            field_dict["BinId4"] = bin_id_4
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if amt_cost_src is not UNSET:
            field_dict["AmtCostSrc"] = amt_cost_src
        if pkg_mul is not UNSET:
            field_dict["PkgMul"] = pkg_mul
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if ven_name is not UNSET:
            field_dict["VenName"] = ven_name
        if stock_ctl is not UNSET:
            field_dict["StockCtl"] = stock_ctl
        if qty_oh is not UNSET:
            field_dict["QtyOH"] = qty_oh
        if qty_ohs is not UNSET:
            field_dict["QtyOHS"] = qty_ohs
        if qty_ohb is not UNSET:
            field_dict["QtyOHB"] = qty_ohb
        if qty_oo is not UNSET:
            field_dict["QtyOO"] = qty_oo
        if qty_ot is not UNSET:
            field_dict["QtyOT"] = qty_ot
        if qty is not UNSET:
            field_dict["Qty"] = qty
        if pri_id is not UNSET:
            field_dict["PriId"] = pri_id
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if amt_price_1 is not UNSET:
            field_dict["AmtPrice1"] = amt_price_1
        if amt_price_default is not UNSET:
            field_dict["AmtPriceDefault"] = amt_price_default
        if amt_core is not UNSET:
            field_dict["AmtCore"] = amt_core
        if amt_extended is not UNSET:
            field_dict["AmtExtended"] = amt_extended
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if amt_price_suggest is not UNSET:
            field_dict["AmtPriceSuggest"] = amt_price_suggest
        if amt_price_sv is not UNSET:
            field_dict["AmtPriceSv"] = amt_price_sv
        if amt_price_suggest_sv is not UNSET:
            field_dict["AmtPriceSuggestSv"] = amt_price_suggest_sv
        if has_sub is not UNSET:
            field_dict["HasSub"] = has_sub
        if has_dup is not UNSET:
            field_dict["HasDup"] = has_dup
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if tax_rate is not UNSET:
            field_dict["TaxRate"] = tax_rate
        if reb_ref is not UNSET:
            field_dict["RebRef"] = reb_ref
        if amt_rebate_pt is not UNSET:
            field_dict["AmtRebatePt"] = amt_rebate_pt
        if amt_rebate_sv is not UNSET:
            field_dict["AmtRebateSv"] = amt_rebate_sv

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_pt_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_itm = _parse_pt_itm(d.pop("PtItm", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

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

        amt_cost = d.pop("AmtCost", UNSET)

        def _parse_amt_cost_src(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_cost_src = _parse_amt_cost_src(d.pop("AmtCostSrc", UNSET))

        pkg_mul = d.pop("PkgMul", UNSET)

        def _parse_cla_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cla_id = _parse_cla_id(d.pop("ClaId", UNSET))

        def _parse_ven_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_name = _parse_ven_name(d.pop("VenName", UNSET))

        stock_ctl = d.pop("StockCtl", UNSET)

        qty_oh = d.pop("QtyOH", UNSET)

        qty_ohs = d.pop("QtyOHS", UNSET)

        qty_ohb = d.pop("QtyOHB", UNSET)

        qty_oo = d.pop("QtyOO", UNSET)

        qty_ot = d.pop("QtyOT", UNSET)

        qty = d.pop("Qty", UNSET)

        def _parse_pri_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pri_id = _parse_pri_id(d.pop("PriId", UNSET))

        amt_price = d.pop("AmtPrice", UNSET)

        amt_price_1 = d.pop("AmtPrice1", UNSET)

        amt_price_default = d.pop("AmtPriceDefault", UNSET)

        amt_core = d.pop("AmtCore", UNSET)

        amt_extended = d.pop("AmtExtended", UNSET)

        typ = d.pop("Typ", UNSET)

        amt_price_suggest = d.pop("AmtPriceSuggest", UNSET)

        amt_price_sv = d.pop("AmtPriceSv", UNSET)

        amt_price_suggest_sv = d.pop("AmtPriceSuggestSv", UNSET)

        has_sub = d.pop("HasSub", UNSET)

        has_dup = d.pop("HasDup", UNSET)

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        tax_rate = d.pop("TaxRate", UNSET)

        def _parse_reb_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reb_ref = _parse_reb_ref(d.pop("RebRef", UNSET))

        amt_rebate_pt = d.pop("AmtRebatePt", UNSET)

        amt_rebate_sv = d.pop("AmtRebateSv", UNSET)

        psapiptqteselbulk = cls(
            pt_itm=pt_itm,
            itm_typ=itm_typ,
            des=des,
            bin_id_1=bin_id_1,
            bin_id_2=bin_id_2,
            bin_id_3=bin_id_3,
            bin_id_4=bin_id_4,
            amt_cost=amt_cost,
            amt_cost_src=amt_cost_src,
            pkg_mul=pkg_mul,
            cla_id=cla_id,
            ven_name=ven_name,
            stock_ctl=stock_ctl,
            qty_oh=qty_oh,
            qty_ohs=qty_ohs,
            qty_ohb=qty_ohb,
            qty_oo=qty_oo,
            qty_ot=qty_ot,
            qty=qty,
            pri_id=pri_id,
            amt_price=amt_price,
            amt_price_1=amt_price_1,
            amt_price_default=amt_price_default,
            amt_core=amt_core,
            amt_extended=amt_extended,
            typ=typ,
            amt_price_suggest=amt_price_suggest,
            amt_price_sv=amt_price_sv,
            amt_price_suggest_sv=amt_price_suggest_sv,
            has_sub=has_sub,
            has_dup=has_dup,
            tax_id=tax_id,
            tax_rate=tax_rate,
            reb_ref=reb_ref,
            amt_rebate_pt=amt_rebate_pt,
            amt_rebate_sv=amt_rebate_sv,
        )

        return psapiptqteselbulk

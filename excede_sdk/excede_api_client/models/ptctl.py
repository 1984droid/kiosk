from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTCTL")


@_attrs_define
class PTCTL:
    id: None | str | Unset = UNSET
    bin_id: None | str | Unset = UNSET
    pct_variance_threshold: float | Unset = UNSET
    amt_variance_threshold: float | Unset = UNSET
    never_invalidate_qty_var: int | Unset = UNSET
    allow_below_qty_oh: int | Unset = UNSET
    allow_amt_cost: int | Unset = UNSET
    pri_id_special: None | str | Unset = UNSET
    pri_id_next_special: None | str | Unset = UNSET
    date_next_special: datetime.datetime | Unset = UNSET
    pri_id_default: None | str | Unset = UNSET
    tax_id_core: None | str | Unset = UNSET
    auto_fill_backorders: int | Unset = UNSET
    sls_id_auto: int | Unset = UNSET
    sls_id_prefix: None | str | Unset = UNSET
    sls_id_last: int | Unset = UNSET
    estimate_sls_id_prefix: None | str | Unset = UNSET
    estimate_sls_id_last: int | Unset = UNSET
    pur_id_auto: int | Unset = UNSET
    pur_id_prefix: None | str | Unset = UNSET
    pur_id_last: int | Unset = UNSET
    adj_id_auto: int | Unset = UNSET
    adj_id_prefix: None | str | Unset = UNSET
    adj_id_last: int | Unset = UNSET
    trf_id_auto: int | Unset = UNSET
    trf_id_prefix: None | str | Unset = UNSET
    trf_id_last: int | Unset = UNSET
    exempt_core_return: int | Unset = UNSET
    date_cycle_start: datetime.datetime | Unset = UNSET
    date_cycle_end: datetime.datetime | Unset = UNSET
    days_cycle_week: int | Unset = UNSET
    random: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        bin_id: None | str | Unset
        if isinstance(self.bin_id, Unset):
            bin_id = UNSET
        else:
            bin_id = self.bin_id

        pct_variance_threshold = self.pct_variance_threshold

        amt_variance_threshold = self.amt_variance_threshold

        never_invalidate_qty_var = self.never_invalidate_qty_var

        allow_below_qty_oh = self.allow_below_qty_oh

        allow_amt_cost = self.allow_amt_cost

        pri_id_special: None | str | Unset
        if isinstance(self.pri_id_special, Unset):
            pri_id_special = UNSET
        else:
            pri_id_special = self.pri_id_special

        pri_id_next_special: None | str | Unset
        if isinstance(self.pri_id_next_special, Unset):
            pri_id_next_special = UNSET
        else:
            pri_id_next_special = self.pri_id_next_special

        date_next_special: str | Unset = UNSET
        if not isinstance(self.date_next_special, Unset):
            date_next_special = self.date_next_special.isoformat()

        pri_id_default: None | str | Unset
        if isinstance(self.pri_id_default, Unset):
            pri_id_default = UNSET
        else:
            pri_id_default = self.pri_id_default

        tax_id_core: None | str | Unset
        if isinstance(self.tax_id_core, Unset):
            tax_id_core = UNSET
        else:
            tax_id_core = self.tax_id_core

        auto_fill_backorders = self.auto_fill_backorders

        sls_id_auto = self.sls_id_auto

        sls_id_prefix: None | str | Unset
        if isinstance(self.sls_id_prefix, Unset):
            sls_id_prefix = UNSET
        else:
            sls_id_prefix = self.sls_id_prefix

        sls_id_last = self.sls_id_last

        estimate_sls_id_prefix: None | str | Unset
        if isinstance(self.estimate_sls_id_prefix, Unset):
            estimate_sls_id_prefix = UNSET
        else:
            estimate_sls_id_prefix = self.estimate_sls_id_prefix

        estimate_sls_id_last = self.estimate_sls_id_last

        pur_id_auto = self.pur_id_auto

        pur_id_prefix: None | str | Unset
        if isinstance(self.pur_id_prefix, Unset):
            pur_id_prefix = UNSET
        else:
            pur_id_prefix = self.pur_id_prefix

        pur_id_last = self.pur_id_last

        adj_id_auto = self.adj_id_auto

        adj_id_prefix: None | str | Unset
        if isinstance(self.adj_id_prefix, Unset):
            adj_id_prefix = UNSET
        else:
            adj_id_prefix = self.adj_id_prefix

        adj_id_last = self.adj_id_last

        trf_id_auto = self.trf_id_auto

        trf_id_prefix: None | str | Unset
        if isinstance(self.trf_id_prefix, Unset):
            trf_id_prefix = UNSET
        else:
            trf_id_prefix = self.trf_id_prefix

        trf_id_last = self.trf_id_last

        exempt_core_return = self.exempt_core_return

        date_cycle_start: str | Unset = UNSET
        if not isinstance(self.date_cycle_start, Unset):
            date_cycle_start = self.date_cycle_start.isoformat()

        date_cycle_end: str | Unset = UNSET
        if not isinstance(self.date_cycle_end, Unset):
            date_cycle_end = self.date_cycle_end.isoformat()

        days_cycle_week = self.days_cycle_week

        random = self.random

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if bin_id is not UNSET:
            field_dict["BinId"] = bin_id
        if pct_variance_threshold is not UNSET:
            field_dict["PctVarianceThreshold"] = pct_variance_threshold
        if amt_variance_threshold is not UNSET:
            field_dict["AmtVarianceThreshold"] = amt_variance_threshold
        if never_invalidate_qty_var is not UNSET:
            field_dict["NeverInvalidateQtyVar"] = never_invalidate_qty_var
        if allow_below_qty_oh is not UNSET:
            field_dict["AllowBelowQtyOH"] = allow_below_qty_oh
        if allow_amt_cost is not UNSET:
            field_dict["AllowAmtCost"] = allow_amt_cost
        if pri_id_special is not UNSET:
            field_dict["PriIdSpecial"] = pri_id_special
        if pri_id_next_special is not UNSET:
            field_dict["PriIdNextSpecial"] = pri_id_next_special
        if date_next_special is not UNSET:
            field_dict["DateNextSpecial"] = date_next_special
        if pri_id_default is not UNSET:
            field_dict["PriIdDefault"] = pri_id_default
        if tax_id_core is not UNSET:
            field_dict["TaxIdCore"] = tax_id_core
        if auto_fill_backorders is not UNSET:
            field_dict["AutoFillBackorders"] = auto_fill_backorders
        if sls_id_auto is not UNSET:
            field_dict["SlsIdAuto"] = sls_id_auto
        if sls_id_prefix is not UNSET:
            field_dict["SlsIdPrefix"] = sls_id_prefix
        if sls_id_last is not UNSET:
            field_dict["SlsIdLast"] = sls_id_last
        if estimate_sls_id_prefix is not UNSET:
            field_dict["EstimateSlsIdPrefix"] = estimate_sls_id_prefix
        if estimate_sls_id_last is not UNSET:
            field_dict["EstimateSlsIdLast"] = estimate_sls_id_last
        if pur_id_auto is not UNSET:
            field_dict["PurIdAuto"] = pur_id_auto
        if pur_id_prefix is not UNSET:
            field_dict["PurIdPrefix"] = pur_id_prefix
        if pur_id_last is not UNSET:
            field_dict["PurIdLast"] = pur_id_last
        if adj_id_auto is not UNSET:
            field_dict["AdjIdAuto"] = adj_id_auto
        if adj_id_prefix is not UNSET:
            field_dict["AdjIdPrefix"] = adj_id_prefix
        if adj_id_last is not UNSET:
            field_dict["AdjIdLast"] = adj_id_last
        if trf_id_auto is not UNSET:
            field_dict["TrfIdAuto"] = trf_id_auto
        if trf_id_prefix is not UNSET:
            field_dict["TrfIdPrefix"] = trf_id_prefix
        if trf_id_last is not UNSET:
            field_dict["TrfIdLast"] = trf_id_last
        if exempt_core_return is not UNSET:
            field_dict["ExemptCoreReturn"] = exempt_core_return
        if date_cycle_start is not UNSET:
            field_dict["DateCycleStart"] = date_cycle_start
        if date_cycle_end is not UNSET:
            field_dict["DateCycleEnd"] = date_cycle_end
        if days_cycle_week is not UNSET:
            field_dict["DaysCycleWeek"] = days_cycle_week
        if random is not UNSET:
            field_dict["Random"] = random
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

        def _parse_bin_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id = _parse_bin_id(d.pop("BinId", UNSET))

        pct_variance_threshold = d.pop("PctVarianceThreshold", UNSET)

        amt_variance_threshold = d.pop("AmtVarianceThreshold", UNSET)

        never_invalidate_qty_var = d.pop("NeverInvalidateQtyVar", UNSET)

        allow_below_qty_oh = d.pop("AllowBelowQtyOH", UNSET)

        allow_amt_cost = d.pop("AllowAmtCost", UNSET)

        def _parse_pri_id_special(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pri_id_special = _parse_pri_id_special(d.pop("PriIdSpecial", UNSET))

        def _parse_pri_id_next_special(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pri_id_next_special = _parse_pri_id_next_special(d.pop("PriIdNextSpecial", UNSET))

        _date_next_special = d.pop("DateNextSpecial", UNSET)
        date_next_special: datetime.datetime | Unset
        if isinstance(_date_next_special, Unset):
            date_next_special = UNSET
        else:
            date_next_special = isoparse(_date_next_special)

        def _parse_pri_id_default(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pri_id_default = _parse_pri_id_default(d.pop("PriIdDefault", UNSET))

        def _parse_tax_id_core(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id_core = _parse_tax_id_core(d.pop("TaxIdCore", UNSET))

        auto_fill_backorders = d.pop("AutoFillBackorders", UNSET)

        sls_id_auto = d.pop("SlsIdAuto", UNSET)

        def _parse_sls_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id_prefix = _parse_sls_id_prefix(d.pop("SlsIdPrefix", UNSET))

        sls_id_last = d.pop("SlsIdLast", UNSET)

        def _parse_estimate_sls_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimate_sls_id_prefix = _parse_estimate_sls_id_prefix(d.pop("EstimateSlsIdPrefix", UNSET))

        estimate_sls_id_last = d.pop("EstimateSlsIdLast", UNSET)

        pur_id_auto = d.pop("PurIdAuto", UNSET)

        def _parse_pur_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_id_prefix = _parse_pur_id_prefix(d.pop("PurIdPrefix", UNSET))

        pur_id_last = d.pop("PurIdLast", UNSET)

        adj_id_auto = d.pop("AdjIdAuto", UNSET)

        def _parse_adj_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        adj_id_prefix = _parse_adj_id_prefix(d.pop("AdjIdPrefix", UNSET))

        adj_id_last = d.pop("AdjIdLast", UNSET)

        trf_id_auto = d.pop("TrfIdAuto", UNSET)

        def _parse_trf_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trf_id_prefix = _parse_trf_id_prefix(d.pop("TrfIdPrefix", UNSET))

        trf_id_last = d.pop("TrfIdLast", UNSET)

        exempt_core_return = d.pop("ExemptCoreReturn", UNSET)

        _date_cycle_start = d.pop("DateCycleStart", UNSET)
        date_cycle_start: datetime.datetime | Unset
        if isinstance(_date_cycle_start, Unset):
            date_cycle_start = UNSET
        else:
            date_cycle_start = isoparse(_date_cycle_start)

        _date_cycle_end = d.pop("DateCycleEnd", UNSET)
        date_cycle_end: datetime.datetime | Unset
        if isinstance(_date_cycle_end, Unset):
            date_cycle_end = UNSET
        else:
            date_cycle_end = isoparse(_date_cycle_end)

        days_cycle_week = d.pop("DaysCycleWeek", UNSET)

        random = d.pop("Random", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptctl = cls(
            id=id,
            bin_id=bin_id,
            pct_variance_threshold=pct_variance_threshold,
            amt_variance_threshold=amt_variance_threshold,
            never_invalidate_qty_var=never_invalidate_qty_var,
            allow_below_qty_oh=allow_below_qty_oh,
            allow_amt_cost=allow_amt_cost,
            pri_id_special=pri_id_special,
            pri_id_next_special=pri_id_next_special,
            date_next_special=date_next_special,
            pri_id_default=pri_id_default,
            tax_id_core=tax_id_core,
            auto_fill_backorders=auto_fill_backorders,
            sls_id_auto=sls_id_auto,
            sls_id_prefix=sls_id_prefix,
            sls_id_last=sls_id_last,
            estimate_sls_id_prefix=estimate_sls_id_prefix,
            estimate_sls_id_last=estimate_sls_id_last,
            pur_id_auto=pur_id_auto,
            pur_id_prefix=pur_id_prefix,
            pur_id_last=pur_id_last,
            adj_id_auto=adj_id_auto,
            adj_id_prefix=adj_id_prefix,
            adj_id_last=adj_id_last,
            trf_id_auto=trf_id_auto,
            trf_id_prefix=trf_id_prefix,
            trf_id_last=trf_id_last,
            exempt_core_return=exempt_core_return,
            date_cycle_start=date_cycle_start,
            date_cycle_end=date_cycle_end,
            days_cycle_week=days_cycle_week,
            random=random,
            ts=ts,
        )

        return ptctl

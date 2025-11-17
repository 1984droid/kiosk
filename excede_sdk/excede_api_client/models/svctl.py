from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVCTL")


@_attrs_define
class SVCTL:
    id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    tax_id_shop_supplies: None | str | Unset = UNSET
    shop_supplies_pct: float | Unset = UNSET
    shop_supplies_based_on: int | Unset = UNSET
    shop_supplies_amt_min: float | Unset = UNSET
    shop_supplies_amt_max: float | Unset = UNSET
    inc_shop_supplies_on_job_prices: int | Unset = UNSET
    tax_id_diagnostic: None | str | Unset = UNSET
    diagnostic_pct: float | Unset = UNSET
    diagnostic_based_on: int | Unset = UNSET
    diagnostic_amt_min: float | Unset = UNSET
    diagnostic_amt_max: float | Unset = UNSET
    inc_diagnostic_on_job_prices: int | Unset = UNSET
    mins_per_segment: int | Unset = UNSET
    tech_ownership: int | Unset = UNSET
    use_tax_id_exempt_labor: int | Unset = UNSET
    use_hrs_flat: int | Unset = UNSET
    allow_multi_emp_id_lbr: int | Unset = UNSET
    sls_id_auto: int | Unset = UNSET
    sls_id_prefix: None | str | Unset = UNSET
    sls_id_last: int | Unset = UNSET
    estimate_sls_id_prefix: None | str | Unset = UNSET
    estimate_sls_id_last: int | Unset = UNSET
    pur_id_auto: int | Unset = UNSET
    pur_id_prefix: None | str | Unset = UNSET
    pur_id_last: int | Unset = UNSET
    pp_deadline_dayof_week: int | None | Unset = UNSET
    pp_deadline_timeof_day: datetime.datetime | None | Unset = UNSET
    pp_deadline_days: int | None | Unset = UNSET
    mca_id_payroll: None | str | Unset = UNSET
    emp_id_wip: None | str | Unset = UNSET
    use_role_for_hrs_flat: int | Unset = UNSET
    enable_flagging: int | Unset = UNSET
    inc_flat: int | Unset = UNSET
    inc_hourly: int | Unset = UNSET
    posted_only: int | Unset = UNSET
    auto_post: int | Unset = UNSET
    require_odom_in: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        tax_id_shop_supplies: None | str | Unset
        if isinstance(self.tax_id_shop_supplies, Unset):
            tax_id_shop_supplies = UNSET
        else:
            tax_id_shop_supplies = self.tax_id_shop_supplies

        shop_supplies_pct = self.shop_supplies_pct

        shop_supplies_based_on = self.shop_supplies_based_on

        shop_supplies_amt_min = self.shop_supplies_amt_min

        shop_supplies_amt_max = self.shop_supplies_amt_max

        inc_shop_supplies_on_job_prices = self.inc_shop_supplies_on_job_prices

        tax_id_diagnostic: None | str | Unset
        if isinstance(self.tax_id_diagnostic, Unset):
            tax_id_diagnostic = UNSET
        else:
            tax_id_diagnostic = self.tax_id_diagnostic

        diagnostic_pct = self.diagnostic_pct

        diagnostic_based_on = self.diagnostic_based_on

        diagnostic_amt_min = self.diagnostic_amt_min

        diagnostic_amt_max = self.diagnostic_amt_max

        inc_diagnostic_on_job_prices = self.inc_diagnostic_on_job_prices

        mins_per_segment = self.mins_per_segment

        tech_ownership = self.tech_ownership

        use_tax_id_exempt_labor = self.use_tax_id_exempt_labor

        use_hrs_flat = self.use_hrs_flat

        allow_multi_emp_id_lbr = self.allow_multi_emp_id_lbr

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

        pp_deadline_dayof_week: int | None | Unset
        if isinstance(self.pp_deadline_dayof_week, Unset):
            pp_deadline_dayof_week = UNSET
        else:
            pp_deadline_dayof_week = self.pp_deadline_dayof_week

        pp_deadline_timeof_day: None | str | Unset
        if isinstance(self.pp_deadline_timeof_day, Unset):
            pp_deadline_timeof_day = UNSET
        elif isinstance(self.pp_deadline_timeof_day, datetime.datetime):
            pp_deadline_timeof_day = self.pp_deadline_timeof_day.isoformat()
        else:
            pp_deadline_timeof_day = self.pp_deadline_timeof_day

        pp_deadline_days: int | None | Unset
        if isinstance(self.pp_deadline_days, Unset):
            pp_deadline_days = UNSET
        else:
            pp_deadline_days = self.pp_deadline_days

        mca_id_payroll: None | str | Unset
        if isinstance(self.mca_id_payroll, Unset):
            mca_id_payroll = UNSET
        else:
            mca_id_payroll = self.mca_id_payroll

        emp_id_wip: None | str | Unset
        if isinstance(self.emp_id_wip, Unset):
            emp_id_wip = UNSET
        else:
            emp_id_wip = self.emp_id_wip

        use_role_for_hrs_flat = self.use_role_for_hrs_flat

        enable_flagging = self.enable_flagging

        inc_flat = self.inc_flat

        inc_hourly = self.inc_hourly

        posted_only = self.posted_only

        auto_post = self.auto_post

        require_odom_in = self.require_odom_in

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if tax_id_shop_supplies is not UNSET:
            field_dict["TaxIdShopSupplies"] = tax_id_shop_supplies
        if shop_supplies_pct is not UNSET:
            field_dict["ShopSuppliesPct"] = shop_supplies_pct
        if shop_supplies_based_on is not UNSET:
            field_dict["ShopSuppliesBasedOn"] = shop_supplies_based_on
        if shop_supplies_amt_min is not UNSET:
            field_dict["ShopSuppliesAmtMin"] = shop_supplies_amt_min
        if shop_supplies_amt_max is not UNSET:
            field_dict["ShopSuppliesAmtMax"] = shop_supplies_amt_max
        if inc_shop_supplies_on_job_prices is not UNSET:
            field_dict["IncShopSuppliesOnJobPrices"] = inc_shop_supplies_on_job_prices
        if tax_id_diagnostic is not UNSET:
            field_dict["TaxIdDiagnostic"] = tax_id_diagnostic
        if diagnostic_pct is not UNSET:
            field_dict["DiagnosticPct"] = diagnostic_pct
        if diagnostic_based_on is not UNSET:
            field_dict["DiagnosticBasedOn"] = diagnostic_based_on
        if diagnostic_amt_min is not UNSET:
            field_dict["DiagnosticAmtMin"] = diagnostic_amt_min
        if diagnostic_amt_max is not UNSET:
            field_dict["DiagnosticAmtMax"] = diagnostic_amt_max
        if inc_diagnostic_on_job_prices is not UNSET:
            field_dict["IncDiagnosticOnJobPrices"] = inc_diagnostic_on_job_prices
        if mins_per_segment is not UNSET:
            field_dict["MinsPerSegment"] = mins_per_segment
        if tech_ownership is not UNSET:
            field_dict["TechOwnership"] = tech_ownership
        if use_tax_id_exempt_labor is not UNSET:
            field_dict["UseTaxIdExemptLabor"] = use_tax_id_exempt_labor
        if use_hrs_flat is not UNSET:
            field_dict["UseHrsFlat"] = use_hrs_flat
        if allow_multi_emp_id_lbr is not UNSET:
            field_dict["AllowMultiEmpIdLbr"] = allow_multi_emp_id_lbr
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
        if pp_deadline_dayof_week is not UNSET:
            field_dict["PPDeadlineDayofWeek"] = pp_deadline_dayof_week
        if pp_deadline_timeof_day is not UNSET:
            field_dict["PPDeadlineTimeofDay"] = pp_deadline_timeof_day
        if pp_deadline_days is not UNSET:
            field_dict["PPDeadlineDays"] = pp_deadline_days
        if mca_id_payroll is not UNSET:
            field_dict["McaIdPayroll"] = mca_id_payroll
        if emp_id_wip is not UNSET:
            field_dict["EmpIdWIP"] = emp_id_wip
        if use_role_for_hrs_flat is not UNSET:
            field_dict["UseRoleForHrsFlat"] = use_role_for_hrs_flat
        if enable_flagging is not UNSET:
            field_dict["EnableFlagging"] = enable_flagging
        if inc_flat is not UNSET:
            field_dict["IncFlat"] = inc_flat
        if inc_hourly is not UNSET:
            field_dict["IncHourly"] = inc_hourly
        if posted_only is not UNSET:
            field_dict["PostedOnly"] = posted_only
        if auto_post is not UNSET:
            field_dict["AutoPost"] = auto_post
        if require_odom_in is not UNSET:
            field_dict["RequireOdomIn"] = require_odom_in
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

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_tax_id_shop_supplies(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id_shop_supplies = _parse_tax_id_shop_supplies(d.pop("TaxIdShopSupplies", UNSET))

        shop_supplies_pct = d.pop("ShopSuppliesPct", UNSET)

        shop_supplies_based_on = d.pop("ShopSuppliesBasedOn", UNSET)

        shop_supplies_amt_min = d.pop("ShopSuppliesAmtMin", UNSET)

        shop_supplies_amt_max = d.pop("ShopSuppliesAmtMax", UNSET)

        inc_shop_supplies_on_job_prices = d.pop("IncShopSuppliesOnJobPrices", UNSET)

        def _parse_tax_id_diagnostic(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id_diagnostic = _parse_tax_id_diagnostic(d.pop("TaxIdDiagnostic", UNSET))

        diagnostic_pct = d.pop("DiagnosticPct", UNSET)

        diagnostic_based_on = d.pop("DiagnosticBasedOn", UNSET)

        diagnostic_amt_min = d.pop("DiagnosticAmtMin", UNSET)

        diagnostic_amt_max = d.pop("DiagnosticAmtMax", UNSET)

        inc_diagnostic_on_job_prices = d.pop("IncDiagnosticOnJobPrices", UNSET)

        mins_per_segment = d.pop("MinsPerSegment", UNSET)

        tech_ownership = d.pop("TechOwnership", UNSET)

        use_tax_id_exempt_labor = d.pop("UseTaxIdExemptLabor", UNSET)

        use_hrs_flat = d.pop("UseHrsFlat", UNSET)

        allow_multi_emp_id_lbr = d.pop("AllowMultiEmpIdLbr", UNSET)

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

        def _parse_pp_deadline_dayof_week(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pp_deadline_dayof_week = _parse_pp_deadline_dayof_week(d.pop("PPDeadlineDayofWeek", UNSET))

        def _parse_pp_deadline_timeof_day(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pp_deadline_timeof_day_type_0 = isoparse(data)

                return pp_deadline_timeof_day_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        pp_deadline_timeof_day = _parse_pp_deadline_timeof_day(d.pop("PPDeadlineTimeofDay", UNSET))

        def _parse_pp_deadline_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pp_deadline_days = _parse_pp_deadline_days(d.pop("PPDeadlineDays", UNSET))

        def _parse_mca_id_payroll(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_payroll = _parse_mca_id_payroll(d.pop("McaIdPayroll", UNSET))

        def _parse_emp_id_wip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_wip = _parse_emp_id_wip(d.pop("EmpIdWIP", UNSET))

        use_role_for_hrs_flat = d.pop("UseRoleForHrsFlat", UNSET)

        enable_flagging = d.pop("EnableFlagging", UNSET)

        inc_flat = d.pop("IncFlat", UNSET)

        inc_hourly = d.pop("IncHourly", UNSET)

        posted_only = d.pop("PostedOnly", UNSET)

        auto_post = d.pop("AutoPost", UNSET)

        require_odom_in = d.pop("RequireOdomIn", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svctl = cls(
            id=id,
            cus_id=cus_id,
            tax_id_shop_supplies=tax_id_shop_supplies,
            shop_supplies_pct=shop_supplies_pct,
            shop_supplies_based_on=shop_supplies_based_on,
            shop_supplies_amt_min=shop_supplies_amt_min,
            shop_supplies_amt_max=shop_supplies_amt_max,
            inc_shop_supplies_on_job_prices=inc_shop_supplies_on_job_prices,
            tax_id_diagnostic=tax_id_diagnostic,
            diagnostic_pct=diagnostic_pct,
            diagnostic_based_on=diagnostic_based_on,
            diagnostic_amt_min=diagnostic_amt_min,
            diagnostic_amt_max=diagnostic_amt_max,
            inc_diagnostic_on_job_prices=inc_diagnostic_on_job_prices,
            mins_per_segment=mins_per_segment,
            tech_ownership=tech_ownership,
            use_tax_id_exempt_labor=use_tax_id_exempt_labor,
            use_hrs_flat=use_hrs_flat,
            allow_multi_emp_id_lbr=allow_multi_emp_id_lbr,
            sls_id_auto=sls_id_auto,
            sls_id_prefix=sls_id_prefix,
            sls_id_last=sls_id_last,
            estimate_sls_id_prefix=estimate_sls_id_prefix,
            estimate_sls_id_last=estimate_sls_id_last,
            pur_id_auto=pur_id_auto,
            pur_id_prefix=pur_id_prefix,
            pur_id_last=pur_id_last,
            pp_deadline_dayof_week=pp_deadline_dayof_week,
            pp_deadline_timeof_day=pp_deadline_timeof_day,
            pp_deadline_days=pp_deadline_days,
            mca_id_payroll=mca_id_payroll,
            emp_id_wip=emp_id_wip,
            use_role_for_hrs_flat=use_role_for_hrs_flat,
            enable_flagging=enable_flagging,
            inc_flat=inc_flat,
            inc_hourly=inc_hourly,
            posted_only=posted_only,
            auto_post=auto_post,
            require_odom_in=require_odom_in,
            ts=ts,
        )

        return svctl

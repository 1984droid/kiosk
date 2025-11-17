from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVSLSITM")


@_attrs_define
class SVSLSITM:
    id: int | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    ops_id: int | Unset = UNSET
    itm_typ: int | Unset = UNSET
    sv_itm: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    cla_id: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    amt_price: float | Unset = UNSET
    amt_price_suggest: float | Unset = UNSET
    amt_cost: float | Unset = UNSET
    amt_rebate: float | Unset = UNSET
    qty_ship: float | Unset = UNSET
    qty_backorder: float | Unset = UNSET
    hrs_flat: float | Unset = UNSET
    hrs_bill: float | Unset = UNSET
    hrs_cost: float | Unset = UNSET
    hrs_actual: float | Unset = UNSET
    mins_per_segment: int | Unset = UNSET
    use_hrs_flat: int | Unset = UNSET
    complete: int | Unset = UNSET
    date_pay_period: datetime.datetime | Unset = UNSET
    emp_id_lbr: None | str | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_id_spn: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        ops_id = self.ops_id

        itm_typ = self.itm_typ

        sv_itm: None | str | Unset
        if isinstance(self.sv_itm, Unset):
            sv_itm = UNSET
        else:
            sv_itm = self.sv_itm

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

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        amt_price = self.amt_price

        amt_price_suggest = self.amt_price_suggest

        amt_cost = self.amt_cost

        amt_rebate = self.amt_rebate

        qty_ship = self.qty_ship

        qty_backorder = self.qty_backorder

        hrs_flat = self.hrs_flat

        hrs_bill = self.hrs_bill

        hrs_cost = self.hrs_cost

        hrs_actual = self.hrs_actual

        mins_per_segment = self.mins_per_segment

        use_hrs_flat = self.use_hrs_flat

        complete = self.complete

        date_pay_period: str | Unset = UNSET
        if not isinstance(self.date_pay_period, Unset):
            date_pay_period = self.date_pay_period.isoformat()

        emp_id_lbr: None | str | Unset
        if isinstance(self.emp_id_lbr, Unset):
            emp_id_lbr = UNSET
        else:
            emp_id_lbr = self.emp_id_lbr

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        emp_id_spn: None | str | Unset
        if isinstance(self.emp_id_spn, Unset):
            emp_id_spn = UNSET
        else:
            emp_id_spn = self.emp_id_spn

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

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
        if ops_id is not UNSET:
            field_dict["OpsId"] = ops_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if sv_itm is not UNSET:
            field_dict["SvItm"] = sv_itm
        if des is not UNSET:
            field_dict["Des"] = des
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if amt_price_suggest is not UNSET:
            field_dict["AmtPriceSuggest"] = amt_price_suggest
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if amt_rebate is not UNSET:
            field_dict["AmtRebate"] = amt_rebate
        if qty_ship is not UNSET:
            field_dict["QtyShip"] = qty_ship
        if qty_backorder is not UNSET:
            field_dict["QtyBackorder"] = qty_backorder
        if hrs_flat is not UNSET:
            field_dict["HrsFlat"] = hrs_flat
        if hrs_bill is not UNSET:
            field_dict["HrsBill"] = hrs_bill
        if hrs_cost is not UNSET:
            field_dict["HrsCost"] = hrs_cost
        if hrs_actual is not UNSET:
            field_dict["HrsActual"] = hrs_actual
        if mins_per_segment is not UNSET:
            field_dict["MinsPerSegment"] = mins_per_segment
        if use_hrs_flat is not UNSET:
            field_dict["UseHrsFlat"] = use_hrs_flat
        if complete is not UNSET:
            field_dict["Complete"] = complete
        if date_pay_period is not UNSET:
            field_dict["DatePayPeriod"] = date_pay_period
        if emp_id_lbr is not UNSET:
            field_dict["EmpIdLbr"] = emp_id_lbr
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_id_spn is not UNSET:
            field_dict["EmpIdSpn"] = emp_id_spn
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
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

        ops_id = d.pop("OpsId", UNSET)

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_sv_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sv_itm = _parse_sv_itm(d.pop("SvItm", UNSET))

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

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("Reason", UNSET))

        amt_price = d.pop("AmtPrice", UNSET)

        amt_price_suggest = d.pop("AmtPriceSuggest", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        amt_rebate = d.pop("AmtRebate", UNSET)

        qty_ship = d.pop("QtyShip", UNSET)

        qty_backorder = d.pop("QtyBackorder", UNSET)

        hrs_flat = d.pop("HrsFlat", UNSET)

        hrs_bill = d.pop("HrsBill", UNSET)

        hrs_cost = d.pop("HrsCost", UNSET)

        hrs_actual = d.pop("HrsActual", UNSET)

        mins_per_segment = d.pop("MinsPerSegment", UNSET)

        use_hrs_flat = d.pop("UseHrsFlat", UNSET)

        complete = d.pop("Complete", UNSET)

        _date_pay_period = d.pop("DatePayPeriod", UNSET)
        date_pay_period: datetime.datetime | Unset
        if isinstance(_date_pay_period, Unset):
            date_pay_period = UNSET
        else:
            date_pay_period = isoparse(_date_pay_period)

        def _parse_emp_id_lbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_lbr = _parse_emp_id_lbr(d.pop("EmpIdLbr", UNSET))

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_emp_id_spn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_spn = _parse_emp_id_spn(d.pop("EmpIdSpn", UNSET))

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

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svslsitm = cls(
            id=id,
            sls_id=sls_id,
            ops_id=ops_id,
            itm_typ=itm_typ,
            sv_itm=sv_itm,
            des=des,
            cla_id=cla_id,
            reason=reason,
            amt_price=amt_price,
            amt_price_suggest=amt_price_suggest,
            amt_cost=amt_cost,
            amt_rebate=amt_rebate,
            qty_ship=qty_ship,
            qty_backorder=qty_backorder,
            hrs_flat=hrs_flat,
            hrs_bill=hrs_bill,
            hrs_cost=hrs_cost,
            hrs_actual=hrs_actual,
            mins_per_segment=mins_per_segment,
            use_hrs_flat=use_hrs_flat,
            complete=complete,
            date_pay_period=date_pay_period,
            emp_id_lbr=emp_id_lbr,
            tax_id=tax_id,
            emp_id=emp_id,
            emp_id_spn=emp_id_spn,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return svslsitm

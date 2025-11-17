from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTPURITM")


@_attrs_define
class PTPURITM:
    id: int | Unset = UNSET
    pur_id: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    pt_itm: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    amt_cost_order: float | Unset = UNSET
    amt_cost_receive: float | Unset = UNSET
    qty_order: float | Unset = UNSET
    qty_receive: float | Unset = UNSET
    stock_order_ratio: float | Unset = UNSET
    amt_cost_stock: float | Unset = UNSET
    qty_stock: float | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_expect: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    status: int | Unset = UNSET
    acknowledgement: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        pur_id: None | str | Unset
        if isinstance(self.pur_id, Unset):
            pur_id = UNSET
        else:
            pur_id = self.pur_id

        itm_typ = self.itm_typ

        pt_itm: None | str | Unset
        if isinstance(self.pt_itm, Unset):
            pt_itm = UNSET
        else:
            pt_itm = self.pt_itm

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        amt_cost_order = self.amt_cost_order

        amt_cost_receive = self.amt_cost_receive

        qty_order = self.qty_order

        qty_receive = self.qty_receive

        stock_order_ratio = self.stock_order_ratio

        amt_cost_stock = self.amt_cost_stock

        qty_stock = self.qty_stock

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_expect: str | Unset = UNSET
        if not isinstance(self.date_expect, Unset):
            date_expect = self.date_expect.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        status = self.status

        acknowledgement: None | str | Unset
        if isinstance(self.acknowledgement, Unset):
            acknowledgement = UNSET
        else:
            acknowledgement = self.acknowledgement

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if pur_id is not UNSET:
            field_dict["PurId"] = pur_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if pt_itm is not UNSET:
            field_dict["PtItm"] = pt_itm
        if des is not UNSET:
            field_dict["Des"] = des
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if amt_cost_order is not UNSET:
            field_dict["AmtCostOrder"] = amt_cost_order
        if amt_cost_receive is not UNSET:
            field_dict["AmtCostReceive"] = amt_cost_receive
        if qty_order is not UNSET:
            field_dict["QtyOrder"] = qty_order
        if qty_receive is not UNSET:
            field_dict["QtyReceive"] = qty_receive
        if stock_order_ratio is not UNSET:
            field_dict["StockOrderRatio"] = stock_order_ratio
        if amt_cost_stock is not UNSET:
            field_dict["AmtCostStock"] = amt_cost_stock
        if qty_stock is not UNSET:
            field_dict["QtyStock"] = qty_stock
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_expect is not UNSET:
            field_dict["DateExpect"] = date_expect
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if status is not UNSET:
            field_dict["Status"] = status
        if acknowledgement is not UNSET:
            field_dict["Acknowledgement"] = acknowledgement
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_pur_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_id = _parse_pur_id(d.pop("PurId", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_pt_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_itm = _parse_pt_itm(d.pop("PtItm", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("Reason", UNSET))

        amt_cost_order = d.pop("AmtCostOrder", UNSET)

        amt_cost_receive = d.pop("AmtCostReceive", UNSET)

        qty_order = d.pop("QtyOrder", UNSET)

        qty_receive = d.pop("QtyReceive", UNSET)

        stock_order_ratio = d.pop("StockOrderRatio", UNSET)

        amt_cost_stock = d.pop("AmtCostStock", UNSET)

        qty_stock = d.pop("QtyStock", UNSET)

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

        _date_expect = d.pop("DateExpect", UNSET)
        date_expect: datetime.datetime | Unset
        if isinstance(_date_expect, Unset):
            date_expect = UNSET
        else:
            date_expect = isoparse(_date_expect)

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        status = d.pop("Status", UNSET)

        def _parse_acknowledgement(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acknowledgement = _parse_acknowledgement(d.pop("Acknowledgement", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptpuritm = cls(
            id=id,
            pur_id=pur_id,
            itm_typ=itm_typ,
            pt_itm=pt_itm,
            des=des,
            reason=reason,
            amt_cost_order=amt_cost_order,
            amt_cost_receive=amt_cost_receive,
            qty_order=qty_order,
            qty_receive=qty_receive,
            stock_order_ratio=stock_order_ratio,
            amt_cost_stock=amt_cost_stock,
            qty_stock=qty_stock,
            emp_id=emp_id,
            date_create=date_create,
            date_expect=date_expect,
            date_update=date_update,
            status=status,
            acknowledgement=acknowledgement,
            ts=ts,
        )

        return ptpuritm

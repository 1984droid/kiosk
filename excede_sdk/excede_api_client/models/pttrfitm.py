from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTTRFITM")


@_attrs_define
class PTTRFITM:
    id: int | Unset = UNSET
    trf_id: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    pt_itm_sent: None | str | Unset = UNSET
    pt_itm_accept: None | str | Unset = UNSET
    qty_request: float | Unset = UNSET
    qty_sent: float | Unset = UNSET
    qty_accept: float | Unset = UNSET
    amt_cost: float | Unset = UNSET
    amt_freight: float | Unset = UNSET
    reason: None | str | Unset = UNSET
    status: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_id_req: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        trf_id: None | str | Unset
        if isinstance(self.trf_id, Unset):
            trf_id = UNSET
        else:
            trf_id = self.trf_id

        itm_typ = self.itm_typ

        pt_itm_sent: None | str | Unset
        if isinstance(self.pt_itm_sent, Unset):
            pt_itm_sent = UNSET
        else:
            pt_itm_sent = self.pt_itm_sent

        pt_itm_accept: None | str | Unset
        if isinstance(self.pt_itm_accept, Unset):
            pt_itm_accept = UNSET
        else:
            pt_itm_accept = self.pt_itm_accept

        qty_request = self.qty_request

        qty_sent = self.qty_sent

        qty_accept = self.qty_accept

        amt_cost = self.amt_cost

        amt_freight = self.amt_freight

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        status = self.status

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        emp_id_req: None | str | Unset
        if isinstance(self.emp_id_req, Unset):
            emp_id_req = UNSET
        else:
            emp_id_req = self.emp_id_req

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
        if trf_id is not UNSET:
            field_dict["TrfId"] = trf_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if pt_itm_sent is not UNSET:
            field_dict["PtItmSent"] = pt_itm_sent
        if pt_itm_accept is not UNSET:
            field_dict["PtItmAccept"] = pt_itm_accept
        if qty_request is not UNSET:
            field_dict["QtyRequest"] = qty_request
        if qty_sent is not UNSET:
            field_dict["QtySent"] = qty_sent
        if qty_accept is not UNSET:
            field_dict["QtyAccept"] = qty_accept
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if amt_freight is not UNSET:
            field_dict["AmtFreight"] = amt_freight
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if status is not UNSET:
            field_dict["Status"] = status
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_id_req is not UNSET:
            field_dict["EmpIdReq"] = emp_id_req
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

        def _parse_trf_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trf_id = _parse_trf_id(d.pop("TrfId", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_pt_itm_sent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_itm_sent = _parse_pt_itm_sent(d.pop("PtItmSent", UNSET))

        def _parse_pt_itm_accept(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pt_itm_accept = _parse_pt_itm_accept(d.pop("PtItmAccept", UNSET))

        qty_request = d.pop("QtyRequest", UNSET)

        qty_sent = d.pop("QtySent", UNSET)

        qty_accept = d.pop("QtyAccept", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        amt_freight = d.pop("AmtFreight", UNSET)

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("Reason", UNSET))

        status = d.pop("Status", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_emp_id_req(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_req = _parse_emp_id_req(d.pop("EmpIdReq", UNSET))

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

        pttrfitm = cls(
            id=id,
            trf_id=trf_id,
            itm_typ=itm_typ,
            pt_itm_sent=pt_itm_sent,
            pt_itm_accept=pt_itm_accept,
            qty_request=qty_request,
            qty_sent=qty_sent,
            qty_accept=qty_accept,
            amt_cost=amt_cost,
            amt_freight=amt_freight,
            reason=reason,
            status=status,
            emp_id=emp_id,
            emp_id_req=emp_id_req,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return pttrfitm

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVCOD")


@_attrs_define
class SVCOD:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    amt_price: float | Unset = UNSET
    amt_cost: float | Unset = UNSET
    cost_reqd: int | Unset = UNSET
    mthd_pct: int | Unset = UNSET
    tax_id: None | str | Unset = UNSET
    ven_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    cur_exch: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        itm_typ = self.itm_typ

        amt_price = self.amt_price

        amt_cost = self.amt_cost

        cost_reqd = self.cost_reqd

        mthd_pct = self.mthd_pct

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        ven_id: None | str | Unset
        if isinstance(self.ven_id, Unset):
            ven_id = UNSET
        else:
            ven_id = self.ven_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        cur_exch = self.cur_exch

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if des is not UNSET:
            field_dict["Des"] = des
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if cost_reqd is not UNSET:
            field_dict["CostReqd"] = cost_reqd
        if mthd_pct is not UNSET:
            field_dict["MthdPct"] = mthd_pct
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if ven_id is not UNSET:
            field_dict["VenId"] = ven_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if cur_exch is not UNSET:
            field_dict["CurExch"] = cur_exch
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

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        amt_price = d.pop("AmtPrice", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        cost_reqd = d.pop("CostReqd", UNSET)

        mthd_pct = d.pop("MthdPct", UNSET)

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        def _parse_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id = _parse_ven_id(d.pop("VenId", UNSET))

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

        cur_exch = d.pop("CurExch", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svcod = cls(
            id=id,
            des=des,
            itm_typ=itm_typ,
            amt_price=amt_price,
            amt_cost=amt_cost,
            cost_reqd=cost_reqd,
            mthd_pct=mthd_pct,
            tax_id=tax_id,
            ven_id=ven_id,
            date_create=date_create,
            date_update=date_update,
            cur_exch=cur_exch,
            ts=ts,
        )

        return svcod

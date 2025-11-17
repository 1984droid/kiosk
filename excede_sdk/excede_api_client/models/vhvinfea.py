from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHVINFEA")


@_attrs_define
class VHVINFEA:
    unt_id: None | str | Unset = UNSET
    fea_id: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    des: None | str | Unset = UNSET
    amt_adj_price: float | Unset = UNSET
    amt_adj_cost: float | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        fea_id: None | str | Unset
        if isinstance(self.fea_id, Unset):
            fea_id = UNSET
        else:
            fea_id = self.fea_id

        itm_typ = self.itm_typ

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        amt_adj_price = self.amt_adj_price

        amt_adj_cost = self.amt_adj_cost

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
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if fea_id is not UNSET:
            field_dict["FeaId"] = fea_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if des is not UNSET:
            field_dict["Des"] = des
        if amt_adj_price is not UNSET:
            field_dict["AmtAdjPrice"] = amt_adj_price
        if amt_adj_cost is not UNSET:
            field_dict["AmtAdjCost"] = amt_adj_cost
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

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_fea_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fea_id = _parse_fea_id(d.pop("FeaId", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        amt_adj_price = d.pop("AmtAdjPrice", UNSET)

        amt_adj_cost = d.pop("AmtAdjCost", UNSET)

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

        vhvinfea = cls(
            unt_id=unt_id,
            fea_id=fea_id,
            itm_typ=itm_typ,
            des=des,
            amt_adj_price=amt_adj_price,
            amt_adj_cost=amt_adj_cost,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return vhvinfea

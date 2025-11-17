from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COVENPUR")


@_attrs_define
class COVENPUR:
    ven_id: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    origin: int | Unset = UNSET
    date_purchase: datetime.datetime | Unset = UNSET
    amt_pur: float | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ven_id: None | str | Unset
        if isinstance(self.ven_id, Unset):
            ven_id = UNSET
        else:
            ven_id = self.ven_id

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        origin = self.origin

        date_purchase: str | Unset = UNSET
        if not isinstance(self.date_purchase, Unset):
            date_purchase = self.date_purchase.isoformat()

        amt_pur = self.amt_pur

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ven_id is not UNSET:
            field_dict["VenId"] = ven_id
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if date_purchase is not UNSET:
            field_dict["DatePurchase"] = date_purchase
        if amt_pur is not UNSET:
            field_dict["AmtPur"] = amt_pur
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_ven_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_id = _parse_ven_id(d.pop("VenId", UNSET))

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        origin = d.pop("Origin", UNSET)

        _date_purchase = d.pop("DatePurchase", UNSET)
        date_purchase: datetime.datetime | Unset
        if isinstance(_date_purchase, Unset):
            date_purchase = UNSET
        else:
            date_purchase = isoparse(_date_purchase)

        amt_pur = d.pop("AmtPur", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        covenpur = cls(
            ven_id=ven_id,
            date_update=date_update,
            origin=origin,
            date_purchase=date_purchase,
            amt_pur=amt_pur,
            ts=ts,
        )

        return covenpur

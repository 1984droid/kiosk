from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PRVHVINHIS")


@_attrs_define
class PRVHVINHIS:
    date_update: datetime.datetime | Unset = UNSET
    origin: int | Unset = UNSET
    xref: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    amt_price: float | None | Unset = UNSET
    amt_cost: float | None | Unset = UNSET
    his: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        origin = self.origin

        xref: None | str | Unset
        if isinstance(self.xref, Unset):
            xref = UNSET
        else:
            xref = self.xref

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        amt_price: float | None | Unset
        if isinstance(self.amt_price, Unset):
            amt_price = UNSET
        else:
            amt_price = self.amt_price

        amt_cost: float | None | Unset
        if isinstance(self.amt_cost, Unset):
            amt_cost = UNSET
        else:
            amt_cost = self.amt_cost

        his = self.his

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if xref is not UNSET:
            field_dict["Xref"] = xref
        if name is not UNSET:
            field_dict["Name"] = name
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if his is not UNSET:
            field_dict["His"] = his

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        origin = d.pop("Origin", UNSET)

        def _parse_xref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        xref = _parse_xref(d.pop("Xref", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_amt_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_price = _parse_amt_price(d.pop("AmtPrice", UNSET))

        def _parse_amt_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_cost = _parse_amt_cost(d.pop("AmtCost", UNSET))

        his = d.pop("His", UNSET)

        prvhvinhis = cls(
            date_update=date_update,
            origin=origin,
            xref=xref,
            name=name,
            amt_price=amt_price,
            amt_cost=amt_cost,
            his=his,
        )

        return prvhvinhis

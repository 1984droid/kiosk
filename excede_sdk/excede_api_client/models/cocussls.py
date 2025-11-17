from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCUSSLS")


@_attrs_define
class COCUSSLS:
    cus_id: None | str | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    origin: int | Unset = UNSET
    date_sale: datetime.datetime | Unset = UNSET
    amt_sales: float | Unset = UNSET
    amt_cos: float | Unset = UNSET
    amt_gross: float | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        origin = self.origin

        date_sale: str | Unset = UNSET
        if not isinstance(self.date_sale, Unset):
            date_sale = self.date_sale.isoformat()

        amt_sales = self.amt_sales

        amt_cos = self.amt_cos

        amt_gross = self.amt_gross

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if date_sale is not UNSET:
            field_dict["DateSale"] = date_sale
        if amt_sales is not UNSET:
            field_dict["AmtSales"] = amt_sales
        if amt_cos is not UNSET:
            field_dict["AmtCos"] = amt_cos
        if amt_gross is not UNSET:
            field_dict["AmtGross"] = amt_gross
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        origin = d.pop("Origin", UNSET)

        _date_sale = d.pop("DateSale", UNSET)
        date_sale: datetime.datetime | Unset
        if isinstance(_date_sale, Unset):
            date_sale = UNSET
        else:
            date_sale = isoparse(_date_sale)

        amt_sales = d.pop("AmtSales", UNSET)

        amt_cos = d.pop("AmtCos", UNSET)

        amt_gross = d.pop("AmtGross", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cocussls = cls(
            cus_id=cus_id,
            date_update=date_update,
            origin=origin,
            date_sale=date_sale,
            amt_sales=amt_sales,
            amt_cos=amt_cos,
            amt_gross=amt_gross,
            ts=ts,
        )

        return cocussls

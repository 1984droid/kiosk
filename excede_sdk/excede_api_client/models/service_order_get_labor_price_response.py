from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceOrderGetLaborPriceResponse")


@_attrs_define
class ServiceOrderGetLaborPriceResponse:
    amt_price: float | Unset = UNSET
    hrs_bill_mul: float | Unset = UNSET
    cur_exch: int | Unset = UNSET
    price_lock: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        amt_price = self.amt_price

        hrs_bill_mul = self.hrs_bill_mul

        cur_exch = self.cur_exch

        price_lock = self.price_lock

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if hrs_bill_mul is not UNSET:
            field_dict["HrsBillMul"] = hrs_bill_mul
        if cur_exch is not UNSET:
            field_dict["CurExch"] = cur_exch
        if price_lock is not UNSET:
            field_dict["PriceLock"] = price_lock

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amt_price = d.pop("AmtPrice", UNSET)

        hrs_bill_mul = d.pop("HrsBillMul", UNSET)

        cur_exch = d.pop("CurExch", UNSET)

        price_lock = d.pop("PriceLock", UNSET)

        service_order_get_labor_price_response = cls(
            amt_price=amt_price,
            hrs_bill_mul=hrs_bill_mul,
            cur_exch=cur_exch,
            price_lock=price_lock,
        )

        return service_order_get_labor_price_response

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LRBILCON")


@_attrs_define
class LRBILCON:
    id: int | Unset = UNSET
    bil_id: None | str | Unset = UNSET
    con_id: None | str | Unset = UNSET
    prd: int | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    amt_cost: float | Unset = UNSET
    amt_subtotal: float | Unset = UNSET
    amt_tax_1: float | Unset = UNSET
    amt_tax_2: float | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        bil_id: None | str | Unset
        if isinstance(self.bil_id, Unset):
            bil_id = UNSET
        else:
            bil_id = self.bil_id

        con_id: None | str | Unset
        if isinstance(self.con_id, Unset):
            con_id = UNSET
        else:
            con_id = self.con_id

        prd = self.prd

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        count_items = self.count_items

        amt_cost = self.amt_cost

        amt_subtotal = self.amt_subtotal

        amt_tax_1 = self.amt_tax_1

        amt_tax_2 = self.amt_tax_2

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if bil_id is not UNSET:
            field_dict["BilId"] = bil_id
        if con_id is not UNSET:
            field_dict["ConId"] = con_id
        if prd is not UNSET:
            field_dict["Prd"] = prd
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if amt_subtotal is not UNSET:
            field_dict["AmtSubtotal"] = amt_subtotal
        if amt_tax_1 is not UNSET:
            field_dict["AmtTax1"] = amt_tax_1
        if amt_tax_2 is not UNSET:
            field_dict["AmtTax2"] = amt_tax_2
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_bil_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bil_id = _parse_bil_id(d.pop("BilId", UNSET))

        def _parse_con_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_id = _parse_con_id(d.pop("ConId", UNSET))

        prd = d.pop("Prd", UNSET)

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        count_items = d.pop("CountItems", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        amt_subtotal = d.pop("AmtSubtotal", UNSET)

        amt_tax_1 = d.pop("AmtTax1", UNSET)

        amt_tax_2 = d.pop("AmtTax2", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        lrbilcon = cls(
            id=id,
            bil_id=bil_id,
            con_id=con_id,
            prd=prd,
            unt_id=unt_id,
            count_items=count_items,
            amt_cost=amt_cost,
            amt_subtotal=amt_subtotal,
            amt_tax_1=amt_tax_1,
            amt_tax_2=amt_tax_2,
            ts=ts,
        )

        return lrbilcon

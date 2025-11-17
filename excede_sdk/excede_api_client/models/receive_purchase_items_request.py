from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReceivePurchaseItemsRequest")


@_attrs_define
class ReceivePurchaseItemsRequest:
    itm_id: int | Unset = UNSET
    qty: float | Unset = UNSET
    cost: float | Unset = UNSET
    ack: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    pwd: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        itm_id = self.itm_id

        qty = self.qty

        cost = self.cost

        ack: None | str | Unset
        if isinstance(self.ack, Unset):
            ack = UNSET
        else:
            ack = self.ack

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        pwd: None | str | Unset
        if isinstance(self.pwd, Unset):
            pwd = UNSET
        else:
            pwd = self.pwd

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if itm_id is not UNSET:
            field_dict["ItmId"] = itm_id
        if qty is not UNSET:
            field_dict["Qty"] = qty
        if cost is not UNSET:
            field_dict["Cost"] = cost
        if ack is not UNSET:
            field_dict["Ack"] = ack
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if pwd is not UNSET:
            field_dict["Pwd"] = pwd

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        itm_id = d.pop("ItmId", UNSET)

        qty = d.pop("Qty", UNSET)

        cost = d.pop("Cost", UNSET)

        def _parse_ack(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ack = _parse_ack(d.pop("Ack", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_pwd(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pwd = _parse_pwd(d.pop("Pwd", UNSET))

        receive_purchase_items_request = cls(
            itm_id=itm_id,
            qty=qty,
            cost=cost,
            ack=ack,
            emp_id=emp_id,
            pwd=pwd,
        )

        return receive_purchase_items_request

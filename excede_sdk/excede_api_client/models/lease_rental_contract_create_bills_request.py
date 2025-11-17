from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LeaseRentalContractCreateBillsRequest")


@_attrs_define
class LeaseRentalContractCreateBillsRequest:
    con_id_list: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        con_id_list: list[str] | None | Unset
        if isinstance(self.con_id_list, Unset):
            con_id_list = UNSET
        elif isinstance(self.con_id_list, list):
            con_id_list = self.con_id_list

        else:
            con_id_list = self.con_id_list

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if con_id_list is not UNSET:
            field_dict["ConIdList"] = con_id_list

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_con_id_list(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                con_id_list_type_0 = cast(list[str], data)

                return con_id_list_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        con_id_list = _parse_con_id_list(d.pop("ConIdList", UNSET))

        lease_rental_contract_create_bills_request = cls(
            con_id_list=con_id_list,
        )

        return lease_rental_contract_create_bills_request

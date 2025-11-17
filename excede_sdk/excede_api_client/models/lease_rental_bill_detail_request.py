from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.db_search_criteria import DbSearchCriteria


T = TypeVar("T", bound="LeaseRentalBillDetailRequest")


@_attrs_define
class LeaseRentalBillDetailRequest:
    brn_id: None | str | Unset = UNSET
    con_id: None | str | Unset = UNSET
    search_criteria: DbSearchCriteria | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        con_id: None | str | Unset
        if isinstance(self.con_id, Unset):
            con_id = UNSET
        else:
            con_id = self.con_id

        search_criteria: dict[str, Any] | Unset = UNSET
        if not isinstance(self.search_criteria, Unset):
            search_criteria = self.search_criteria.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if con_id is not UNSET:
            field_dict["ConId"] = con_id
        if search_criteria is not UNSET:
            field_dict["SearchCriteria"] = search_criteria

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.db_search_criteria import DbSearchCriteria

        d = dict(src_dict)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_con_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_id = _parse_con_id(d.pop("ConId", UNSET))

        _search_criteria = d.pop("SearchCriteria", UNSET)
        search_criteria: DbSearchCriteria | Unset
        if isinstance(_search_criteria, Unset):
            search_criteria = UNSET
        else:
            search_criteria = DbSearchCriteria.from_dict(_search_criteria)

        lease_rental_bill_detail_request = cls(
            brn_id=brn_id,
            con_id=con_id,
            search_criteria=search_criteria,
        )

        return lease_rental_bill_detail_request

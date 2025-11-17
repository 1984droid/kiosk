from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartQuoteRequest")


@_attrs_define
class PartQuoteRequest:
    brn_id: None | str | Unset = UNSET
    src_id: None | str | Unset = UNSET
    ven_prt_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    qty: float | Unset = UNSET
    include_substitutes: int | Unset = UNSET
    stripped_part: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        src_id: None | str | Unset
        if isinstance(self.src_id, Unset):
            src_id = UNSET
        else:
            src_id = self.src_id

        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        qty = self.qty

        include_substitutes = self.include_substitutes

        stripped_part = self.stripped_part

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if src_id is not UNSET:
            field_dict["SrcId"] = src_id
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if qty is not UNSET:
            field_dict["Qty"] = qty
        if include_substitutes is not UNSET:
            field_dict["IncludeSubstitutes"] = include_substitutes
        if stripped_part is not UNSET:
            field_dict["StrippedPart"] = stripped_part

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_src_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        src_id = _parse_src_id(d.pop("SrcId", UNSET))

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        qty = d.pop("Qty", UNSET)

        include_substitutes = d.pop("IncludeSubstitutes", UNSET)

        stripped_part = d.pop("StrippedPart", UNSET)

        part_quote_request = cls(
            brn_id=brn_id,
            src_id=src_id,
            ven_prt_id=ven_prt_id,
            cus_id=cus_id,
            qty=qty,
            include_substitutes=include_substitutes,
            stripped_part=stripped_part,
        )

        return part_quote_request

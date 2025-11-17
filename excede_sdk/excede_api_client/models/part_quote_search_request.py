from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartQuoteSearchRequest")


@_attrs_define
class PartQuoteSearchRequest:
    brn_id: list[str] | None | Unset = UNSET
    src_id: list[str] | None | Unset = UNSET
    ven_prt_id: list[str] | None | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cla_id: list[str] | None | Unset = UNSET
    qty: float | Unset = UNSET
    include_substitutes: int | Unset = UNSET
    limit: int | None | Unset = UNSET
    skip: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: list[str] | None | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        elif isinstance(self.brn_id, list):
            brn_id = self.brn_id

        else:
            brn_id = self.brn_id

        src_id: list[str] | None | Unset
        if isinstance(self.src_id, Unset):
            src_id = UNSET
        elif isinstance(self.src_id, list):
            src_id = self.src_id

        else:
            src_id = self.src_id

        ven_prt_id: list[str] | None | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        elif isinstance(self.ven_prt_id, list):
            ven_prt_id = self.ven_prt_id

        else:
            ven_prt_id = self.ven_prt_id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        cla_id: list[str] | None | Unset
        if isinstance(self.cla_id, Unset):
            cla_id = UNSET
        elif isinstance(self.cla_id, list):
            cla_id = self.cla_id

        else:
            cla_id = self.cla_id

        qty = self.qty

        include_substitutes = self.include_substitutes

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        skip: int | None | Unset
        if isinstance(self.skip, Unset):
            skip = UNSET
        else:
            skip = self.skip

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
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if qty is not UNSET:
            field_dict["Qty"] = qty
        if include_substitutes is not UNSET:
            field_dict["IncludeSubstitutes"] = include_substitutes
        if limit is not UNSET:
            field_dict["Limit"] = limit
        if skip is not UNSET:
            field_dict["Skip"] = skip

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_brn_id(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                brn_id_type_0 = cast(list[str], data)

                return brn_id_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_src_id(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                src_id_type_0 = cast(list[str], data)

                return src_id_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        src_id = _parse_src_id(d.pop("SrcId", UNSET))

        def _parse_ven_prt_id(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ven_prt_id_type_0 = cast(list[str], data)

                return ven_prt_id_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_cla_id(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cla_id_type_0 = cast(list[str], data)

                return cla_id_type_0
            except:  # noqa: E722
                pass
            return cast(list[str] | None | Unset, data)

        cla_id = _parse_cla_id(d.pop("ClaId", UNSET))

        qty = d.pop("Qty", UNSET)

        include_substitutes = d.pop("IncludeSubstitutes", UNSET)

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("Limit", UNSET))

        def _parse_skip(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        skip = _parse_skip(d.pop("Skip", UNSET))

        part_quote_search_request = cls(
            brn_id=brn_id,
            src_id=src_id,
            ven_prt_id=ven_prt_id,
            cus_id=cus_id,
            cla_id=cla_id,
            qty=qty,
            include_substitutes=include_substitutes,
            limit=limit,
            skip=skip,
        )

        return part_quote_search_request

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVSLSITMEST")


@_attrs_define
class SVSLSITMEST:
    id: int | Unset = UNSET
    itm_id_src: int | None | Unset = UNSET
    itm_id_dst: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        itm_id_src: int | None | Unset
        if isinstance(self.itm_id_src, Unset):
            itm_id_src = UNSET
        else:
            itm_id_src = self.itm_id_src

        itm_id_dst: int | None | Unset
        if isinstance(self.itm_id_dst, Unset):
            itm_id_dst = UNSET
        else:
            itm_id_dst = self.itm_id_dst

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if itm_id_src is not UNSET:
            field_dict["ItmIdSrc"] = itm_id_src
        if itm_id_dst is not UNSET:
            field_dict["ItmIdDst"] = itm_id_dst

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_itm_id_src(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        itm_id_src = _parse_itm_id_src(d.pop("ItmIdSrc", UNSET))

        def _parse_itm_id_dst(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        itm_id_dst = _parse_itm_id_dst(d.pop("ItmIdDst", UNSET))

        svslsitmest = cls(
            id=id,
            itm_id_src=itm_id_src,
            itm_id_dst=itm_id_dst,
        )

        return svslsitmest

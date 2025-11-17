from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AMCOAST")


@_attrs_define
class AMCOAST:
    id: int | Unset = UNSET
    am_id: int | Unset = UNSET
    ast_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        am_id = self.am_id

        ast_id: None | str | Unset
        if isinstance(self.ast_id, Unset):
            ast_id = UNSET
        else:
            ast_id = self.ast_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if am_id is not UNSET:
            field_dict["AmId"] = am_id
        if ast_id is not UNSET:
            field_dict["AstId"] = ast_id
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        am_id = d.pop("AmId", UNSET)

        def _parse_ast_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ast_id = _parse_ast_id(d.pop("AstId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        amcoast = cls(
            id=id,
            am_id=am_id,
            ast_id=ast_id,
            ts=ts,
        )

        return amcoast

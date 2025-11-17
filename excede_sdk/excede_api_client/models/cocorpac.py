from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCORPAC")


@_attrs_define
class COCORPAC:
    id: int | Unset = UNSET
    corp_id_other: None | str | Unset = UNSET
    origin: int | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        corp_id_other: None | str | Unset
        if isinstance(self.corp_id_other, Unset):
            corp_id_other = UNSET
        else:
            corp_id_other = self.corp_id_other

        origin = self.origin

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if corp_id_other is not UNSET:
            field_dict["CorpIdOther"] = corp_id_other
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_corp_id_other(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_id_other = _parse_corp_id_other(d.pop("CorpIdOther", UNSET))

        origin = d.pop("Origin", UNSET)

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cocorpac = cls(
            id=id,
            corp_id_other=corp_id_other,
            origin=origin,
            mca_id=mca_id,
            ts=ts,
        )

        return cocorpac

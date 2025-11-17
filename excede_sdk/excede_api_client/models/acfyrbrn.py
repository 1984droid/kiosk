from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACFYRBRN")


@_attrs_define
class ACFYRBRN:
    corp_id: None | str | Unset = UNSET
    fyr_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        corp_id: None | str | Unset
        if isinstance(self.corp_id, Unset):
            corp_id = UNSET
        else:
            corp_id = self.corp_id

        fyr_id: None | str | Unset
        if isinstance(self.fyr_id, Unset):
            fyr_id = UNSET
        else:
            fyr_id = self.fyr_id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if corp_id is not UNSET:
            field_dict["CorpId"] = corp_id
        if fyr_id is not UNSET:
            field_dict["FyrId"] = fyr_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_corp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_id = _parse_corp_id(d.pop("CorpId", UNSET))

        def _parse_fyr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fyr_id = _parse_fyr_id(d.pop("FyrId", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acfyrbrn = cls(
            corp_id=corp_id,
            fyr_id=fyr_id,
            brn_id=brn_id,
            ts=ts,
        )

        return acfyrbrn

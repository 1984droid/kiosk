from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACFYR")


@_attrs_define
class ACFYR:
    corp_id: None | str | Unset = UNSET
    fyr_id: None | str | Unset = UNSET
    mca_id_re: None | str | Unset = UNSET
    multi_corp: int | Unset = UNSET
    closing_to_re: int | Unset = UNSET
    current_fyr: int | Unset = UNSET
    closed: int | Unset = UNSET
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

        mca_id_re: None | str | Unset
        if isinstance(self.mca_id_re, Unset):
            mca_id_re = UNSET
        else:
            mca_id_re = self.mca_id_re

        multi_corp = self.multi_corp

        closing_to_re = self.closing_to_re

        current_fyr = self.current_fyr

        closed = self.closed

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
        if mca_id_re is not UNSET:
            field_dict["McaIdRE"] = mca_id_re
        if multi_corp is not UNSET:
            field_dict["MultiCorp"] = multi_corp
        if closing_to_re is not UNSET:
            field_dict["ClosingToRE"] = closing_to_re
        if current_fyr is not UNSET:
            field_dict["CurrentFyr"] = current_fyr
        if closed is not UNSET:
            field_dict["Closed"] = closed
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

        def _parse_mca_id_re(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_re = _parse_mca_id_re(d.pop("McaIdRE", UNSET))

        multi_corp = d.pop("MultiCorp", UNSET)

        closing_to_re = d.pop("ClosingToRE", UNSET)

        current_fyr = d.pop("CurrentFyr", UNSET)

        closed = d.pop("Closed", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acfyr = cls(
            corp_id=corp_id,
            fyr_id=fyr_id,
            mca_id_re=mca_id_re,
            multi_corp=multi_corp,
            closing_to_re=closing_to_re,
            current_fyr=current_fyr,
            closed=closed,
            ts=ts,
        )

        return acfyr

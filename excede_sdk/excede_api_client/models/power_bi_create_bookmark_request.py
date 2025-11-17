from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PowerBiCreateBookmarkRequest")


@_attrs_define
class PowerBiCreateBookmarkRequest:
    report_name: None | str | Unset = UNSET
    bookmark_name: None | str | Unset = UNSET
    state: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        report_name: None | str | Unset
        if isinstance(self.report_name, Unset):
            report_name = UNSET
        else:
            report_name = self.report_name

        bookmark_name: None | str | Unset
        if isinstance(self.bookmark_name, Unset):
            bookmark_name = UNSET
        else:
            bookmark_name = self.bookmark_name

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if report_name is not UNSET:
            field_dict["ReportName"] = report_name
        if bookmark_name is not UNSET:
            field_dict["BookmarkName"] = bookmark_name
        if state is not UNSET:
            field_dict["State"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_report_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        report_name = _parse_report_name(d.pop("ReportName", UNSET))

        def _parse_bookmark_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bookmark_name = _parse_bookmark_name(d.pop("BookmarkName", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("State", UNSET))

        power_bi_create_bookmark_request = cls(
            report_name=report_name,
            bookmark_name=bookmark_name,
            state=state,
        )

        return power_bi_create_bookmark_request

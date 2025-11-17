from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountGeneralLedgerScheduleOpenRequest")


@_attrs_define
class AccountGeneralLedgerScheduleOpenRequest:
    mca_id: None | str | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    date_cut_off: datetime.datetime | Unset = UNSET
    posted: int | Unset = UNSET
    schedule: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        ctrl: None | str | Unset
        if isinstance(self.ctrl, Unset):
            ctrl = UNSET
        else:
            ctrl = self.ctrl

        date_cut_off: str | Unset = UNSET
        if not isinstance(self.date_cut_off, Unset):
            date_cut_off = self.date_cut_off.isoformat()

        posted = self.posted

        schedule: None | str | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        else:
            schedule = self.schedule

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if date_cut_off is not UNSET:
            field_dict["DateCutOff"] = date_cut_off
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if schedule is not UNSET:
            field_dict["Schedule"] = schedule

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_ctrl(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl = _parse_ctrl(d.pop("Ctrl", UNSET))

        _date_cut_off = d.pop("DateCutOff", UNSET)
        date_cut_off: datetime.datetime | Unset
        if isinstance(_date_cut_off, Unset):
            date_cut_off = UNSET
        else:
            date_cut_off = isoparse(_date_cut_off)

        posted = d.pop("Posted", UNSET)

        def _parse_schedule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule = _parse_schedule(d.pop("Schedule", UNSET))

        account_general_ledger_schedule_open_request = cls(
            mca_id=mca_id,
            ctrl=ctrl,
            date_cut_off=date_cut_off,
            posted=posted,
            schedule=schedule,
        )

        return account_general_ledger_schedule_open_request

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecurringJournalEntryRequest")


@_attrs_define
class RecurringJournalEntryRequest:
    rcr_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    je_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        rcr_id: None | str | Unset
        if isinstance(self.rcr_id, Unset):
            rcr_id = UNSET
        else:
            rcr_id = self.rcr_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        je_id: int | None | Unset
        if isinstance(self.je_id, Unset):
            je_id = UNSET
        else:
            je_id = self.je_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if rcr_id is not UNSET:
            field_dict["RcrId"] = rcr_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if je_id is not UNSET:
            field_dict["JeId"] = je_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_rcr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rcr_id = _parse_rcr_id(d.pop("RcrId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_je_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        je_id = _parse_je_id(d.pop("JeId", UNSET))

        recurring_journal_entry_request = cls(
            rcr_id=rcr_id,
            emp_id=emp_id,
            je_id=je_id,
        )

        return recurring_journal_entry_request

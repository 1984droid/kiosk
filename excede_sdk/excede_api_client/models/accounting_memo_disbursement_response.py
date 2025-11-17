from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountingMemoDisbursementResponse")


@_attrs_define
class AccountingMemoDisbursementResponse:
    mem_id: None | str | Unset = UNSET
    disbursement: bool | Unset = UNSET
    posted: bool | Unset = UNSET
    dsb_id: None | str | Unset = UNSET
    status: int | None | Unset = UNSET
    pymt_mthd: None | str | Unset = UNSET
    check_number: None | str | Unset = UNSET
    date_create: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        mem_id: None | str | Unset
        if isinstance(self.mem_id, Unset):
            mem_id = UNSET
        else:
            mem_id = self.mem_id

        disbursement = self.disbursement

        posted = self.posted

        dsb_id: None | str | Unset
        if isinstance(self.dsb_id, Unset):
            dsb_id = UNSET
        else:
            dsb_id = self.dsb_id

        status: int | None | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        pymt_mthd: None | str | Unset
        if isinstance(self.pymt_mthd, Unset):
            pymt_mthd = UNSET
        else:
            pymt_mthd = self.pymt_mthd

        check_number: None | str | Unset
        if isinstance(self.check_number, Unset):
            check_number = UNSET
        else:
            check_number = self.check_number

        date_create: None | str | Unset
        if isinstance(self.date_create, Unset):
            date_create = UNSET
        elif isinstance(self.date_create, datetime.datetime):
            date_create = self.date_create.isoformat()
        else:
            date_create = self.date_create

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if mem_id is not UNSET:
            field_dict["MemId"] = mem_id
        if disbursement is not UNSET:
            field_dict["Disbursement"] = disbursement
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if dsb_id is not UNSET:
            field_dict["DsbId"] = dsb_id
        if status is not UNSET:
            field_dict["Status"] = status
        if pymt_mthd is not UNSET:
            field_dict["PymtMthd"] = pymt_mthd
        if check_number is not UNSET:
            field_dict["CheckNumber"] = check_number
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_mem_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mem_id = _parse_mem_id(d.pop("MemId", UNSET))

        disbursement = d.pop("Disbursement", UNSET)

        posted = d.pop("Posted", UNSET)

        def _parse_dsb_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dsb_id = _parse_dsb_id(d.pop("DsbId", UNSET))

        def _parse_status(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        status = _parse_status(d.pop("Status", UNSET))

        def _parse_pymt_mthd(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pymt_mthd = _parse_pymt_mthd(d.pop("PymtMthd", UNSET))

        def _parse_check_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_number = _parse_check_number(d.pop("CheckNumber", UNSET))

        def _parse_date_create(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_create_type_0 = isoparse(data)

                return date_create_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_create = _parse_date_create(d.pop("DateCreate", UNSET))

        accounting_memo_disbursement_response = cls(
            mem_id=mem_id,
            disbursement=disbursement,
            posted=posted,
            dsb_id=dsb_id,
            status=status,
            pymt_mthd=pymt_mthd,
            check_number=check_number,
            date_create=date_create,
        )

        return accounting_memo_disbursement_response

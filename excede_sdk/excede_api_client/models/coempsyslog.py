from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COEMPSYSLOG")


@_attrs_define
class COEMPSYSLOG:
    id: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_name: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    wsp_name: None | str | Unset = UNSET
    spid: int | Unset = UNSET
    process_id: int | Unset = UNSET
    host_name: None | str | Unset = UNSET
    date_logon: datetime.datetime | Unset = UNSET
    date_logoff: datetime.datetime | None | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        emp_name: None | str | Unset
        if isinstance(self.emp_name, Unset):
            emp_name = UNSET
        else:
            emp_name = self.emp_name

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        wsp_name: None | str | Unset
        if isinstance(self.wsp_name, Unset):
            wsp_name = UNSET
        else:
            wsp_name = self.wsp_name

        spid = self.spid

        process_id = self.process_id

        host_name: None | str | Unset
        if isinstance(self.host_name, Unset):
            host_name = UNSET
        else:
            host_name = self.host_name

        date_logon: str | Unset = UNSET
        if not isinstance(self.date_logon, Unset):
            date_logon = self.date_logon.isoformat()

        date_logoff: None | str | Unset
        if isinstance(self.date_logoff, Unset):
            date_logoff = UNSET
        elif isinstance(self.date_logoff, datetime.datetime):
            date_logoff = self.date_logoff.isoformat()
        else:
            date_logoff = self.date_logoff

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_name is not UNSET:
            field_dict["EmpName"] = emp_name
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if wsp_name is not UNSET:
            field_dict["WspName"] = wsp_name
        if spid is not UNSET:
            field_dict["SPID"] = spid
        if process_id is not UNSET:
            field_dict["ProcessId"] = process_id
        if host_name is not UNSET:
            field_dict["HostName"] = host_name
        if date_logon is not UNSET:
            field_dict["DateLogon"] = date_logon
        if date_logoff is not UNSET:
            field_dict["DateLogoff"] = date_logoff
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_emp_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_name = _parse_emp_name(d.pop("EmpName", UNSET))

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_wsp_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wsp_name = _parse_wsp_name(d.pop("WspName", UNSET))

        spid = d.pop("SPID", UNSET)

        process_id = d.pop("ProcessId", UNSET)

        def _parse_host_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        host_name = _parse_host_name(d.pop("HostName", UNSET))

        _date_logon = d.pop("DateLogon", UNSET)
        date_logon: datetime.datetime | Unset
        if isinstance(_date_logon, Unset):
            date_logon = UNSET
        else:
            date_logon = isoparse(_date_logon)

        def _parse_date_logoff(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_logoff_type_0 = isoparse(data)

                return date_logoff_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_logoff = _parse_date_logoff(d.pop("DateLogoff", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        coempsyslog = cls(
            id=id,
            emp_id=emp_id,
            emp_name=emp_name,
            brn_id=brn_id,
            wsp_name=wsp_name,
            spid=spid,
            process_id=process_id,
            host_name=host_name,
            date_logon=date_logon,
            date_logoff=date_logoff,
            ts=ts,
        )

        return coempsyslog

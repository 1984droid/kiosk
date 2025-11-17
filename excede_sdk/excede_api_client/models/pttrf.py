from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTTRF")


@_attrs_define
class PTTRF:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    brn_id_sent: None | str | Unset = UNSET
    emp_id_sent: None | str | Unset = UNSET
    date_sent: datetime.datetime | None | Unset = UNSET
    brn_id_accept: None | str | Unset = UNSET
    emp_id_accept: None | str | Unset = UNSET
    date_accept: datetime.datetime | None | Unset = UNSET
    je_id: int | Unset = UNSET
    posted: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    status: int | Unset = UNSET
    accept_trf_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        count_items = self.count_items

        brn_id_sent: None | str | Unset
        if isinstance(self.brn_id_sent, Unset):
            brn_id_sent = UNSET
        else:
            brn_id_sent = self.brn_id_sent

        emp_id_sent: None | str | Unset
        if isinstance(self.emp_id_sent, Unset):
            emp_id_sent = UNSET
        else:
            emp_id_sent = self.emp_id_sent

        date_sent: None | str | Unset
        if isinstance(self.date_sent, Unset):
            date_sent = UNSET
        elif isinstance(self.date_sent, datetime.datetime):
            date_sent = self.date_sent.isoformat()
        else:
            date_sent = self.date_sent

        brn_id_accept: None | str | Unset
        if isinstance(self.brn_id_accept, Unset):
            brn_id_accept = UNSET
        else:
            brn_id_accept = self.brn_id_accept

        emp_id_accept: None | str | Unset
        if isinstance(self.emp_id_accept, Unset):
            emp_id_accept = UNSET
        else:
            emp_id_accept = self.emp_id_accept

        date_accept: None | str | Unset
        if isinstance(self.date_accept, Unset):
            date_accept = UNSET
        elif isinstance(self.date_accept, datetime.datetime):
            date_accept = self.date_accept.isoformat()
        else:
            date_accept = self.date_accept

        je_id = self.je_id

        posted = self.posted

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        status = self.status

        accept_trf_id: None | str | Unset
        if isinstance(self.accept_trf_id, Unset):
            accept_trf_id = UNSET
        else:
            accept_trf_id = self.accept_trf_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if des is not UNSET:
            field_dict["Des"] = des
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if brn_id_sent is not UNSET:
            field_dict["BrnIdSent"] = brn_id_sent
        if emp_id_sent is not UNSET:
            field_dict["EmpIdSent"] = emp_id_sent
        if date_sent is not UNSET:
            field_dict["DateSent"] = date_sent
        if brn_id_accept is not UNSET:
            field_dict["BrnIdAccept"] = brn_id_accept
        if emp_id_accept is not UNSET:
            field_dict["EmpIdAccept"] = emp_id_accept
        if date_accept is not UNSET:
            field_dict["DateAccept"] = date_accept
        if je_id is not UNSET:
            field_dict["JeId"] = je_id
        if posted is not UNSET:
            field_dict["Posted"] = posted
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if status is not UNSET:
            field_dict["Status"] = status
        if accept_trf_id is not UNSET:
            field_dict["AcceptTrfId"] = accept_trf_id
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        count_items = d.pop("CountItems", UNSET)

        def _parse_brn_id_sent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id_sent = _parse_brn_id_sent(d.pop("BrnIdSent", UNSET))

        def _parse_emp_id_sent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_sent = _parse_emp_id_sent(d.pop("EmpIdSent", UNSET))

        def _parse_date_sent(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_sent_type_0 = isoparse(data)

                return date_sent_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_sent = _parse_date_sent(d.pop("DateSent", UNSET))

        def _parse_brn_id_accept(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id_accept = _parse_brn_id_accept(d.pop("BrnIdAccept", UNSET))

        def _parse_emp_id_accept(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_accept = _parse_emp_id_accept(d.pop("EmpIdAccept", UNSET))

        def _parse_date_accept(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_accept_type_0 = isoparse(data)

                return date_accept_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_accept = _parse_date_accept(d.pop("DateAccept", UNSET))

        je_id = d.pop("JeId", UNSET)

        posted = d.pop("Posted", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        status = d.pop("Status", UNSET)

        def _parse_accept_trf_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accept_trf_id = _parse_accept_trf_id(d.pop("AcceptTrfId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        pttrf = cls(
            id=id,
            des=des,
            count_items=count_items,
            brn_id_sent=brn_id_sent,
            emp_id_sent=emp_id_sent,
            date_sent=date_sent,
            brn_id_accept=brn_id_accept,
            emp_id_accept=emp_id_accept,
            date_accept=date_accept,
            je_id=je_id,
            posted=posted,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            status=status,
            accept_trf_id=accept_trf_id,
            ts=ts,
        )

        return pttrf

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COAPPLOG")


@_attrs_define
class COAPPLOG:
    id: int | Unset = UNSET
    app_id: int | Unset = UNSET
    endpoint: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    body: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    time: int | Unset = UNSET
    date: datetime.datetime | Unset = UNSET
    response: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        app_id = self.app_id

        endpoint: None | str | Unset
        if isinstance(self.endpoint, Unset):
            endpoint = UNSET
        else:
            endpoint = self.endpoint

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        body: None | str | Unset
        if isinstance(self.body, Unset):
            body = UNSET
        else:
            body = self.body

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        time = self.time

        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        response: None | str | Unset
        if isinstance(self.response, Unset):
            response = UNSET
        else:
            response = self.response

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if app_id is not UNSET:
            field_dict["AppId"] = app_id
        if endpoint is not UNSET:
            field_dict["Endpoint"] = endpoint
        if type_ is not UNSET:
            field_dict["Type"] = type_
        if body is not UNSET:
            field_dict["Body"] = body
        if status is not UNSET:
            field_dict["Status"] = status
        if time is not UNSET:
            field_dict["Time"] = time
        if date is not UNSET:
            field_dict["Date"] = date
        if response is not UNSET:
            field_dict["Response"] = response
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        app_id = d.pop("AppId", UNSET)

        def _parse_endpoint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        endpoint = _parse_endpoint(d.pop("Endpoint", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("Type", UNSET))

        def _parse_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body = _parse_body(d.pop("Body", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("Status", UNSET))

        time = d.pop("Time", UNSET)

        _date = d.pop("Date", UNSET)
        date: datetime.datetime | Unset
        if isinstance(_date, Unset):
            date = UNSET
        else:
            date = isoparse(_date)

        def _parse_response(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        response = _parse_response(d.pop("Response", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        coapplog = cls(
            id=id,
            app_id=app_id,
            endpoint=endpoint,
            type_=type_,
            body=body,
            status=status,
            time=time,
            date=date,
            response=response,
            emp_id=emp_id,
        )

        return coapplog

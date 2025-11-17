from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COEMPSEC")


@_attrs_define
class COEMPSEC:
    id: None | str | Unset = UNSET
    auth_type: int | Unset = UNSET
    value: None | str | Unset = UNSET
    principal: None | str | Unset = UNSET
    allow_pin: int | Unset = UNSET
    store_token: int | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        auth_type = self.auth_type

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        principal: None | str | Unset
        if isinstance(self.principal, Unset):
            principal = UNSET
        else:
            principal = self.principal

        allow_pin = self.allow_pin

        store_token = self.store_token

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if auth_type is not UNSET:
            field_dict["AuthType"] = auth_type
        if value is not UNSET:
            field_dict["Value"] = value
        if principal is not UNSET:
            field_dict["Principal"] = principal
        if allow_pin is not UNSET:
            field_dict["AllowPin"] = allow_pin
        if store_token is not UNSET:
            field_dict["StoreToken"] = store_token
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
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

        auth_type = d.pop("AuthType", UNSET)

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("Value", UNSET))

        def _parse_principal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        principal = _parse_principal(d.pop("Principal", UNSET))

        allow_pin = d.pop("AllowPin", UNSET)

        store_token = d.pop("StoreToken", UNSET)

        _date_update = d.pop("DateUpdate", UNSET)
        date_update: datetime.datetime | Unset
        if isinstance(_date_update, Unset):
            date_update = UNSET
        else:
            date_update = isoparse(_date_update)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        coempsec = cls(
            id=id,
            auth_type=auth_type,
            value=value,
            principal=principal,
            allow_pin=allow_pin,
            store_token=store_token,
            date_update=date_update,
            ts=ts,
        )

        return coempsec

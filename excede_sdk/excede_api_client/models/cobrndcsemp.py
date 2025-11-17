from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COBRNDCSEMP")


@_attrs_define
class COBRNDCSEMP:
    id: int | Unset = UNSET
    dcs_typ_id: int | Unset = UNSET
    app_id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    dcs_emp_id: None | str | Unset = UNSET
    dcs_user_name: None | str | Unset = UNSET
    dcs_password: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        dcs_typ_id = self.dcs_typ_id

        app_id = self.app_id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        dcs_emp_id: None | str | Unset
        if isinstance(self.dcs_emp_id, Unset):
            dcs_emp_id = UNSET
        else:
            dcs_emp_id = self.dcs_emp_id

        dcs_user_name: None | str | Unset
        if isinstance(self.dcs_user_name, Unset):
            dcs_user_name = UNSET
        else:
            dcs_user_name = self.dcs_user_name

        dcs_password: None | str | Unset
        if isinstance(self.dcs_password, Unset):
            dcs_password = UNSET
        else:
            dcs_password = self.dcs_password

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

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
        if dcs_typ_id is not UNSET:
            field_dict["DcsTypId"] = dcs_typ_id
        if app_id is not UNSET:
            field_dict["AppId"] = app_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if dcs_emp_id is not UNSET:
            field_dict["DcsEmpId"] = dcs_emp_id
        if dcs_user_name is not UNSET:
            field_dict["DcsUserName"] = dcs_user_name
        if dcs_password is not UNSET:
            field_dict["DcsPassword"] = dcs_password
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        dcs_typ_id = d.pop("DcsTypId", UNSET)

        app_id = d.pop("AppId", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_dcs_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dcs_emp_id = _parse_dcs_emp_id(d.pop("DcsEmpId", UNSET))

        def _parse_dcs_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dcs_user_name = _parse_dcs_user_name(d.pop("DcsUserName", UNSET))

        def _parse_dcs_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dcs_password = _parse_dcs_password(d.pop("DcsPassword", UNSET))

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

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cobrndcsemp = cls(
            id=id,
            dcs_typ_id=dcs_typ_id,
            app_id=app_id,
            brn_id=brn_id,
            emp_id=emp_id,
            dcs_emp_id=dcs_emp_id,
            dcs_user_name=dcs_user_name,
            dcs_password=dcs_password,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return cobrndcsemp

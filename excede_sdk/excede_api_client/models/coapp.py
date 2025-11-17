from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COAPP")


@_attrs_define
class COAPP:
    id: int | Unset = UNSET
    partner_id: int | Unset = UNSET
    name: None | str | Unset = UNSET
    guid: UUID | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    password: None | str | Unset = UNSET
    enable_application: bool | Unset = UNSET
    use_partner_map: bool | Unset = UNSET
    date_update: datetime.datetime | None | Unset = UNSET
    update_emp_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        partner_id = self.partner_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        guid: str | Unset = UNSET
        if not isinstance(self.guid, Unset):
            guid = str(self.guid)

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        enable_application = self.enable_application

        use_partner_map = self.use_partner_map

        date_update: None | str | Unset
        if isinstance(self.date_update, Unset):
            date_update = UNSET
        elif isinstance(self.date_update, datetime.datetime):
            date_update = self.date_update.isoformat()
        else:
            date_update = self.date_update

        update_emp_id: None | str | Unset
        if isinstance(self.update_emp_id, Unset):
            update_emp_id = UNSET
        else:
            update_emp_id = self.update_emp_id

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if partner_id is not UNSET:
            field_dict["PartnerId"] = partner_id
        if name is not UNSET:
            field_dict["Name"] = name
        if guid is not UNSET:
            field_dict["GUID"] = guid
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if password is not UNSET:
            field_dict["Password"] = password
        if enable_application is not UNSET:
            field_dict["EnableApplication"] = enable_application
        if use_partner_map is not UNSET:
            field_dict["UsePartnerMap"] = use_partner_map
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if update_emp_id is not UNSET:
            field_dict["UpdateEmpId"] = update_emp_id
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        partner_id = d.pop("PartnerId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        _guid = d.pop("GUID", UNSET)
        guid: UUID | Unset
        if isinstance(_guid, Unset):
            guid = UNSET
        else:
            guid = UUID(_guid)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("Password", UNSET))

        enable_application = d.pop("EnableApplication", UNSET)

        use_partner_map = d.pop("UsePartnerMap", UNSET)

        def _parse_date_update(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_update_type_0 = isoparse(data)

                return date_update_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_update = _parse_date_update(d.pop("DateUpdate", UNSET))

        def _parse_update_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        update_emp_id = _parse_update_emp_id(d.pop("UpdateEmpId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        coapp = cls(
            id=id,
            partner_id=partner_id,
            name=name,
            guid=guid,
            emp_id=emp_id,
            password=password,
            enable_application=enable_application,
            use_partner_map=use_partner_map,
            date_update=date_update,
            update_emp_id=update_emp_id,
            ts=ts,
        )

        return coapp

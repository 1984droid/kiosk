from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCUSINSCERT")


@_attrs_define
class COCUSINSCERT:
    id: int | Unset = UNSET
    parent_itm_id: int | Unset = UNSET
    cert_typ: int | Unset = UNSET
    vh_typ_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    emp_id_create: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        parent_itm_id = self.parent_itm_id

        cert_typ = self.cert_typ

        vh_typ_id: None | str | Unset
        if isinstance(self.vh_typ_id, Unset):
            vh_typ_id = UNSET
        else:
            vh_typ_id = self.vh_typ_id

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        emp_id_create: None | str | Unset
        if isinstance(self.emp_id_create, Unset):
            emp_id_create = UNSET
        else:
            emp_id_create = self.emp_id_create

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
        if parent_itm_id is not UNSET:
            field_dict["ParentItmId"] = parent_itm_id
        if cert_typ is not UNSET:
            field_dict["CertTyp"] = cert_typ
        if vh_typ_id is not UNSET:
            field_dict["VhTypId"] = vh_typ_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if emp_id_create is not UNSET:
            field_dict["EmpIdCreate"] = emp_id_create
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

        parent_itm_id = d.pop("ParentItmId", UNSET)

        cert_typ = d.pop("CertTyp", UNSET)

        def _parse_vh_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vh_typ_id = _parse_vh_typ_id(d.pop("VhTypId", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_emp_id_create(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_create = _parse_emp_id_create(d.pop("EmpIdCreate", UNSET))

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

        cocusinscert = cls(
            id=id,
            parent_itm_id=parent_itm_id,
            cert_typ=cert_typ,
            vh_typ_id=vh_typ_id,
            unt_id=unt_id,
            emp_id=emp_id,
            emp_id_create=emp_id_create,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return cocusinscert

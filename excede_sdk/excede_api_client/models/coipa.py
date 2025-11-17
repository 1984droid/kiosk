from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COIPA")


@_attrs_define
class COIPA:
    id: int | Unset = UNSET
    pur_origin: int | Unset = UNSET
    receive_pur_id: None | str | Unset = UNSET
    sls_origin: int | Unset = UNSET
    invoice_sls_id: None | str | Unset = UNSET
    emp_id_request: None | str | Unset = UNSET
    emp_id_auth: None | str | Unset = UNSET
    date_auth: datetime.datetime | None | Unset = UNSET
    auth_nbr: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        pur_origin = self.pur_origin

        receive_pur_id: None | str | Unset
        if isinstance(self.receive_pur_id, Unset):
            receive_pur_id = UNSET
        else:
            receive_pur_id = self.receive_pur_id

        sls_origin = self.sls_origin

        invoice_sls_id: None | str | Unset
        if isinstance(self.invoice_sls_id, Unset):
            invoice_sls_id = UNSET
        else:
            invoice_sls_id = self.invoice_sls_id

        emp_id_request: None | str | Unset
        if isinstance(self.emp_id_request, Unset):
            emp_id_request = UNSET
        else:
            emp_id_request = self.emp_id_request

        emp_id_auth: None | str | Unset
        if isinstance(self.emp_id_auth, Unset):
            emp_id_auth = UNSET
        else:
            emp_id_auth = self.emp_id_auth

        date_auth: None | str | Unset
        if isinstance(self.date_auth, Unset):
            date_auth = UNSET
        elif isinstance(self.date_auth, datetime.datetime):
            date_auth = self.date_auth.isoformat()
        else:
            date_auth = self.date_auth

        auth_nbr: None | str | Unset
        if isinstance(self.auth_nbr, Unset):
            auth_nbr = UNSET
        else:
            auth_nbr = self.auth_nbr

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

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
        if pur_origin is not UNSET:
            field_dict["PurOrigin"] = pur_origin
        if receive_pur_id is not UNSET:
            field_dict["ReceivePurId"] = receive_pur_id
        if sls_origin is not UNSET:
            field_dict["SlsOrigin"] = sls_origin
        if invoice_sls_id is not UNSET:
            field_dict["InvoiceSlsId"] = invoice_sls_id
        if emp_id_request is not UNSET:
            field_dict["EmpIdRequest"] = emp_id_request
        if emp_id_auth is not UNSET:
            field_dict["EmpIdAuth"] = emp_id_auth
        if date_auth is not UNSET:
            field_dict["DateAuth"] = date_auth
        if auth_nbr is not UNSET:
            field_dict["AuthNbr"] = auth_nbr
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if des is not UNSET:
            field_dict["Des"] = des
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

        pur_origin = d.pop("PurOrigin", UNSET)

        def _parse_receive_pur_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receive_pur_id = _parse_receive_pur_id(d.pop("ReceivePurId", UNSET))

        sls_origin = d.pop("SlsOrigin", UNSET)

        def _parse_invoice_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_sls_id = _parse_invoice_sls_id(d.pop("InvoiceSlsId", UNSET))

        def _parse_emp_id_request(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_request = _parse_emp_id_request(d.pop("EmpIdRequest", UNSET))

        def _parse_emp_id_auth(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id_auth = _parse_emp_id_auth(d.pop("EmpIdAuth", UNSET))

        def _parse_date_auth(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_auth_type_0 = isoparse(data)

                return date_auth_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_auth = _parse_date_auth(d.pop("DateAuth", UNSET))

        def _parse_auth_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auth_nbr = _parse_auth_nbr(d.pop("AuthNbr", UNSET))

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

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

        coipa = cls(
            id=id,
            pur_origin=pur_origin,
            receive_pur_id=receive_pur_id,
            sls_origin=sls_origin,
            invoice_sls_id=invoice_sls_id,
            emp_id_request=emp_id_request,
            emp_id_auth=emp_id_auth,
            date_auth=date_auth,
            auth_nbr=auth_nbr,
            ref=ref,
            des=des,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return coipa

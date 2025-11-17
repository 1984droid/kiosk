from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCUSAPV")


@_attrs_define
class COCUSAPV:
    id: int | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    origin: int | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    card_nbr: None | str | Unset = UNSET
    date_auth: datetime.datetime | Unset = UNSET
    amt_auth: float | Unset = UNSET
    auth_nbr: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        trm_id: None | str | Unset
        if isinstance(self.trm_id, Unset):
            trm_id = UNSET
        else:
            trm_id = self.trm_id

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        origin = self.origin

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        card_nbr: None | str | Unset
        if isinstance(self.card_nbr, Unset):
            card_nbr = UNSET
        else:
            card_nbr = self.card_nbr

        date_auth: str | Unset = UNSET
        if not isinstance(self.date_auth, Unset):
            date_auth = self.date_auth.isoformat()

        amt_auth = self.amt_auth

        auth_nbr: None | str | Unset
        if isinstance(self.auth_nbr, Unset):
            auth_nbr = UNSET
        else:
            auth_nbr = self.auth_nbr

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if card_nbr is not UNSET:
            field_dict["CardNbr"] = card_nbr
        if date_auth is not UNSET:
            field_dict["DateAuth"] = date_auth
        if amt_auth is not UNSET:
            field_dict["AmtAuth"] = amt_auth
        if auth_nbr is not UNSET:
            field_dict["AuthNbr"] = auth_nbr
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_trm_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trm_id = _parse_trm_id(d.pop("TrmId", UNSET))

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        origin = d.pop("Origin", UNSET)

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        def _parse_card_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        card_nbr = _parse_card_nbr(d.pop("CardNbr", UNSET))

        _date_auth = d.pop("DateAuth", UNSET)
        date_auth: datetime.datetime | Unset
        if isinstance(_date_auth, Unset):
            date_auth = UNSET
        else:
            date_auth = isoparse(_date_auth)

        amt_auth = d.pop("AmtAuth", UNSET)

        def _parse_auth_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auth_nbr = _parse_auth_nbr(d.pop("AuthNbr", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cocusapv = cls(
            id=id,
            cus_id=cus_id,
            trm_id=trm_id,
            sls_id=sls_id,
            origin=origin,
            emp_id=emp_id,
            card_nbr=card_nbr,
            date_auth=date_auth,
            amt_auth=amt_auth,
            auth_nbr=auth_nbr,
            ts=ts,
        )

        return cocusapv

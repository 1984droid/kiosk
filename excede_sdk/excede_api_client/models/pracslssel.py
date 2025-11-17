from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PRACSLSSEL")


@_attrs_define
class PRACSLSSEL:
    brn_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    trm_id: None | str | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    origin: int | Unset = UNSET
    amt_auth: float | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    amt_bal_open: float | Unset = UNSET
    amt_bal_account: float | Unset = UNSET
    amt_cr_limit: float | Unset = UNSET
    amt_cr_limit_invoice: float | Unset = UNSET
    amt_bal_available: float | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        cus_name: None | str | Unset
        if isinstance(self.cus_name, Unset):
            cus_name = UNSET
        else:
            cus_name = self.cus_name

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

        amt_auth = self.amt_auth

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        amt_bal_open = self.amt_bal_open

        amt_bal_account = self.amt_bal_account

        amt_cr_limit = self.amt_cr_limit

        amt_cr_limit_invoice = self.amt_cr_limit_invoice

        amt_bal_available: float | None | Unset
        if isinstance(self.amt_bal_available, Unset):
            amt_bal_available = UNSET
        else:
            amt_bal_available = self.amt_bal_available

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if trm_id is not UNSET:
            field_dict["TrmId"] = trm_id
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if origin is not UNSET:
            field_dict["Origin"] = origin
        if amt_auth is not UNSET:
            field_dict["AmtAuth"] = amt_auth
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if amt_bal_open is not UNSET:
            field_dict["AmtBalOpen"] = amt_bal_open
        if amt_bal_account is not UNSET:
            field_dict["AmtBalAccount"] = amt_bal_account
        if amt_cr_limit is not UNSET:
            field_dict["AmtCrLimit"] = amt_cr_limit
        if amt_cr_limit_invoice is not UNSET:
            field_dict["AmtCrLimitInvoice"] = amt_cr_limit_invoice
        if amt_bal_available is not UNSET:
            field_dict["AmtBalAvailable"] = amt_bal_available

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_cus_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name = _parse_cus_name(d.pop("CusName", UNSET))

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

        amt_auth = d.pop("AmtAuth", UNSET)

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        amt_bal_open = d.pop("AmtBalOpen", UNSET)

        amt_bal_account = d.pop("AmtBalAccount", UNSET)

        amt_cr_limit = d.pop("AmtCrLimit", UNSET)

        amt_cr_limit_invoice = d.pop("AmtCrLimitInvoice", UNSET)

        def _parse_amt_bal_available(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_bal_available = _parse_amt_bal_available(d.pop("AmtBalAvailable", UNSET))

        pracslssel = cls(
            brn_id=brn_id,
            cus_id=cus_id,
            cus_name=cus_name,
            trm_id=trm_id,
            sls_id=sls_id,
            origin=origin,
            amt_auth=amt_auth,
            date_create=date_create,
            amt_bal_open=amt_bal_open,
            amt_bal_account=amt_bal_account,
            amt_cr_limit=amt_cr_limit,
            amt_cr_limit_invoice=amt_cr_limit_invoice,
            amt_bal_available=amt_bal_available,
        )

        return pracslssel

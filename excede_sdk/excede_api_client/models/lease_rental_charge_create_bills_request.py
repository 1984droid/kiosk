from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="LeaseRentalChargeCreateBillsRequest")


@_attrs_define
class LeaseRentalChargeCreateBillsRequest:
    brn_id: None | str | Unset = UNSET
    date_invoice: datetime.datetime | None | Unset = UNSET
    date_not_due_after: datetime.datetime | None | Unset = UNSET
    con_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        date_invoice: None | str | Unset
        if isinstance(self.date_invoice, Unset):
            date_invoice = UNSET
        elif isinstance(self.date_invoice, datetime.datetime):
            date_invoice = self.date_invoice.isoformat()
        else:
            date_invoice = self.date_invoice

        date_not_due_after: None | str | Unset
        if isinstance(self.date_not_due_after, Unset):
            date_not_due_after = UNSET
        elif isinstance(self.date_not_due_after, datetime.datetime):
            date_not_due_after = self.date_not_due_after.isoformat()
        else:
            date_not_due_after = self.date_not_due_after

        con_id: None | str | Unset
        if isinstance(self.con_id, Unset):
            con_id = UNSET
        else:
            con_id = self.con_id

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if date_invoice is not UNSET:
            field_dict["DateInvoice"] = date_invoice
        if date_not_due_after is not UNSET:
            field_dict["DateNotDueAfter"] = date_not_due_after
        if con_id is not UNSET:
            field_dict["ConId"] = con_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id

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

        def _parse_date_invoice(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_invoice_type_0 = isoparse(data)

                return date_invoice_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_invoice = _parse_date_invoice(d.pop("DateInvoice", UNSET))

        def _parse_date_not_due_after(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_not_due_after_type_0 = isoparse(data)

                return date_not_due_after_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_not_due_after = _parse_date_not_due_after(d.pop("DateNotDueAfter", UNSET))

        def _parse_con_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_id = _parse_con_id(d.pop("ConId", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        lease_rental_charge_create_bills_request = cls(
            brn_id=brn_id,
            date_invoice=date_invoice,
            date_not_due_after=date_not_due_after,
            con_id=con_id,
            unt_id=unt_id,
            cus_id=cus_id,
        )

        return lease_rental_charge_create_bills_request

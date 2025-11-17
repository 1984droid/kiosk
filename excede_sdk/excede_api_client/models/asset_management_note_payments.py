from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AssetManagementNotePayments")


@_attrs_define
class AssetManagementNotePayments:
    am_id: int | Unset = UNSET
    asset_typ: int | Unset = UNSET
    des: None | str | Unset = UNSET
    customer: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    unit: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    fleet: None | str | Unset = UNSET
    location: None | str | Unset = UNSET
    branch: None | str | Unset = UNSET
    note: float | Unset = UNSET
    lender: None | str | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    payment: float | Unset = UNSET
    principal: float | Unset = UNSET
    interest: float | Unset = UNSET
    balance: float | Unset = UNSET
    balloon: float | Unset = UNSET
    completion: datetime.datetime | Unset = UNSET
    date_start: datetime.datetime | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    mca_id_db: None | str | Unset = UNSET
    mca_id_cr: None | str | Unset = UNSET
    marketability: int | Unset = UNSET
    model_year: None | str | Unset = UNSET
    date_in_service: datetime.datetime | Unset = UNSET
    payment_date: None | str | Unset = UNSET
    include: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        am_id = self.am_id

        asset_typ = self.asset_typ

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        customer: None | str | Unset
        if isinstance(self.customer, Unset):
            customer = UNSET
        else:
            customer = self.customer

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        fleet: None | str | Unset
        if isinstance(self.fleet, Unset):
            fleet = UNSET
        else:
            fleet = self.fleet

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        branch: None | str | Unset
        if isinstance(self.branch, Unset):
            branch = UNSET
        else:
            branch = self.branch

        note = self.note

        lender: None | str | Unset
        if isinstance(self.lender, Unset):
            lender = UNSET
        else:
            lender = self.lender

        ctrl: None | str | Unset
        if isinstance(self.ctrl, Unset):
            ctrl = UNSET
        else:
            ctrl = self.ctrl

        payment = self.payment

        principal = self.principal

        interest = self.interest

        balance = self.balance

        balloon = self.balloon

        completion: str | Unset = UNSET
        if not isinstance(self.completion, Unset):
            completion = self.completion.isoformat()

        date_start: str | Unset = UNSET
        if not isinstance(self.date_start, Unset):
            date_start = self.date_start.isoformat()

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        mca_id_db: None | str | Unset
        if isinstance(self.mca_id_db, Unset):
            mca_id_db = UNSET
        else:
            mca_id_db = self.mca_id_db

        mca_id_cr: None | str | Unset
        if isinstance(self.mca_id_cr, Unset):
            mca_id_cr = UNSET
        else:
            mca_id_cr = self.mca_id_cr

        marketability = self.marketability

        model_year: None | str | Unset
        if isinstance(self.model_year, Unset):
            model_year = UNSET
        else:
            model_year = self.model_year

        date_in_service: str | Unset = UNSET
        if not isinstance(self.date_in_service, Unset):
            date_in_service = self.date_in_service.isoformat()

        payment_date: None | str | Unset
        if isinstance(self.payment_date, Unset):
            payment_date = UNSET
        else:
            payment_date = self.payment_date

        include = self.include

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if am_id is not UNSET:
            field_dict["AmId"] = am_id
        if asset_typ is not UNSET:
            field_dict["AssetTyp"] = asset_typ
        if des is not UNSET:
            field_dict["Des"] = des
        if customer is not UNSET:
            field_dict["Customer"] = customer
        if type_ is not UNSET:
            field_dict["Type"] = type_
        if unit is not UNSET:
            field_dict["Unit"] = unit
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if fleet is not UNSET:
            field_dict["Fleet"] = fleet
        if location is not UNSET:
            field_dict["Location"] = location
        if branch is not UNSET:
            field_dict["Branch"] = branch
        if note is not UNSET:
            field_dict["Note"] = note
        if lender is not UNSET:
            field_dict["Lender"] = lender
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if payment is not UNSET:
            field_dict["Payment"] = payment
        if principal is not UNSET:
            field_dict["Principal"] = principal
        if interest is not UNSET:
            field_dict["Interest"] = interest
        if balance is not UNSET:
            field_dict["Balance"] = balance
        if balloon is not UNSET:
            field_dict["Balloon"] = balloon
        if completion is not UNSET:
            field_dict["Completion"] = completion
        if date_start is not UNSET:
            field_dict["DateStart"] = date_start
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if mca_id_db is not UNSET:
            field_dict["McaIdDb"] = mca_id_db
        if mca_id_cr is not UNSET:
            field_dict["McaIdCr"] = mca_id_cr
        if marketability is not UNSET:
            field_dict["Marketability"] = marketability
        if model_year is not UNSET:
            field_dict["ModelYear"] = model_year
        if date_in_service is not UNSET:
            field_dict["DateInService"] = date_in_service
        if payment_date is not UNSET:
            field_dict["PaymentDate"] = payment_date
        if include is not UNSET:
            field_dict["Include"] = include

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        am_id = d.pop("AmId", UNSET)

        asset_typ = d.pop("AssetTyp", UNSET)

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_customer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer = _parse_customer(d.pop("Customer", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("Type", UNSET))

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("Unit", UNSET))

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

        def _parse_fleet(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet = _parse_fleet(d.pop("Fleet", UNSET))

        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("Location", UNSET))

        def _parse_branch(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch = _parse_branch(d.pop("Branch", UNSET))

        note = d.pop("Note", UNSET)

        def _parse_lender(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lender = _parse_lender(d.pop("Lender", UNSET))

        def _parse_ctrl(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl = _parse_ctrl(d.pop("Ctrl", UNSET))

        payment = d.pop("Payment", UNSET)

        principal = d.pop("Principal", UNSET)

        interest = d.pop("Interest", UNSET)

        balance = d.pop("Balance", UNSET)

        balloon = d.pop("Balloon", UNSET)

        _completion = d.pop("Completion", UNSET)
        completion: datetime.datetime | Unset
        if isinstance(_completion, Unset):
            completion = UNSET
        else:
            completion = isoparse(_completion)

        _date_start = d.pop("DateStart", UNSET)
        date_start: datetime.datetime | Unset
        if isinstance(_date_start, Unset):
            date_start = UNSET
        else:
            date_start = isoparse(_date_start)

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        def _parse_mca_id_db(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_db = _parse_mca_id_db(d.pop("McaIdDb", UNSET))

        def _parse_mca_id_cr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_cr = _parse_mca_id_cr(d.pop("McaIdCr", UNSET))

        marketability = d.pop("Marketability", UNSET)

        def _parse_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_year = _parse_model_year(d.pop("ModelYear", UNSET))

        _date_in_service = d.pop("DateInService", UNSET)
        date_in_service: datetime.datetime | Unset
        if isinstance(_date_in_service, Unset):
            date_in_service = UNSET
        else:
            date_in_service = isoparse(_date_in_service)

        def _parse_payment_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_date = _parse_payment_date(d.pop("PaymentDate", UNSET))

        include = d.pop("Include", UNSET)

        asset_management_note_payments = cls(
            am_id=am_id,
            asset_typ=asset_typ,
            des=des,
            customer=customer,
            type_=type_,
            unit=unit,
            vin=vin,
            fleet=fleet,
            location=location,
            branch=branch,
            note=note,
            lender=lender,
            ctrl=ctrl,
            payment=payment,
            principal=principal,
            interest=interest,
            balance=balance,
            balloon=balloon,
            completion=completion,
            date_start=date_start,
            mca_id=mca_id,
            mca_id_db=mca_id_db,
            mca_id_cr=mca_id_cr,
            marketability=marketability,
            model_year=model_year,
            date_in_service=date_in_service,
            payment_date=payment_date,
            include=include,
        )

        return asset_management_note_payments

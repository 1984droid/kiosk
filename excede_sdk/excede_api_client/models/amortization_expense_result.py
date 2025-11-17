from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AmortizationExpenseResult")


@_attrs_define
class AmortizationExpenseResult:
    typ_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    fleet_unt_id: None | str | Unset = UNSET
    loc_id: None | str | Unset = UNSET
    marketability: int | Unset = UNSET
    model_year: None | str | Unset = UNSET
    date_in_service: datetime.datetime | Unset = UNSET
    asset_typ: int | Unset = UNSET
    rcr_id: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    date_prev: datetime.datetime | Unset = UNSET
    date_expire: datetime.datetime | Unset = UNSET
    date_next: datetime.datetime | Unset = UNSET
    monthly: float | Unset = UNSET
    xref: None | str | Unset = UNSET
    active: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        typ_id: None | str | Unset
        if isinstance(self.typ_id, Unset):
            typ_id = UNSET
        else:
            typ_id = self.typ_id

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        fleet_unt_id: None | str | Unset
        if isinstance(self.fleet_unt_id, Unset):
            fleet_unt_id = UNSET
        else:
            fleet_unt_id = self.fleet_unt_id

        loc_id: None | str | Unset
        if isinstance(self.loc_id, Unset):
            loc_id = UNSET
        else:
            loc_id = self.loc_id

        marketability = self.marketability

        model_year: None | str | Unset
        if isinstance(self.model_year, Unset):
            model_year = UNSET
        else:
            model_year = self.model_year

        date_in_service: str | Unset = UNSET
        if not isinstance(self.date_in_service, Unset):
            date_in_service = self.date_in_service.isoformat()

        asset_typ = self.asset_typ

        rcr_id: None | str | Unset
        if isinstance(self.rcr_id, Unset):
            rcr_id = UNSET
        else:
            rcr_id = self.rcr_id

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

        date_prev: str | Unset = UNSET
        if not isinstance(self.date_prev, Unset):
            date_prev = self.date_prev.isoformat()

        date_expire: str | Unset = UNSET
        if not isinstance(self.date_expire, Unset):
            date_expire = self.date_expire.isoformat()

        date_next: str | Unset = UNSET
        if not isinstance(self.date_next, Unset):
            date_next = self.date_next.isoformat()

        monthly = self.monthly

        xref: None | str | Unset
        if isinstance(self.xref, Unset):
            xref = UNSET
        else:
            xref = self.xref

        active: None | str | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        else:
            active = self.active

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if typ_id is not UNSET:
            field_dict["TypId"] = typ_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if fleet_unt_id is not UNSET:
            field_dict["FleetUntId"] = fleet_unt_id
        if loc_id is not UNSET:
            field_dict["LocId"] = loc_id
        if marketability is not UNSET:
            field_dict["Marketability"] = marketability
        if model_year is not UNSET:
            field_dict["ModelYear"] = model_year
        if date_in_service is not UNSET:
            field_dict["DateInService"] = date_in_service
        if asset_typ is not UNSET:
            field_dict["AssetTyp"] = asset_typ
        if rcr_id is not UNSET:
            field_dict["RcrId"] = rcr_id
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if date_prev is not UNSET:
            field_dict["DatePrev"] = date_prev
        if date_expire is not UNSET:
            field_dict["DateExpire"] = date_expire
        if date_next is not UNSET:
            field_dict["DateNext"] = date_next
        if monthly is not UNSET:
            field_dict["Monthly"] = monthly
        if xref is not UNSET:
            field_dict["Xref"] = xref
        if active is not UNSET:
            field_dict["Active"] = active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ_id = _parse_typ_id(d.pop("TypId", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

        def _parse_fleet_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet_unt_id = _parse_fleet_unt_id(d.pop("FleetUntId", UNSET))

        def _parse_loc_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        loc_id = _parse_loc_id(d.pop("LocId", UNSET))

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

        asset_typ = d.pop("AssetTyp", UNSET)

        def _parse_rcr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rcr_id = _parse_rcr_id(d.pop("RcrId", UNSET))

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

        _date_prev = d.pop("DatePrev", UNSET)
        date_prev: datetime.datetime | Unset
        if isinstance(_date_prev, Unset):
            date_prev = UNSET
        else:
            date_prev = isoparse(_date_prev)

        _date_expire = d.pop("DateExpire", UNSET)
        date_expire: datetime.datetime | Unset
        if isinstance(_date_expire, Unset):
            date_expire = UNSET
        else:
            date_expire = isoparse(_date_expire)

        _date_next = d.pop("DateNext", UNSET)
        date_next: datetime.datetime | Unset
        if isinstance(_date_next, Unset):
            date_next = UNSET
        else:
            date_next = isoparse(_date_next)

        monthly = d.pop("Monthly", UNSET)

        def _parse_xref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        xref = _parse_xref(d.pop("Xref", UNSET))

        def _parse_active(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        active = _parse_active(d.pop("Active", UNSET))

        amortization_expense_result = cls(
            typ_id=typ_id,
            unt_id=unt_id,
            vin=vin,
            fleet_unt_id=fleet_unt_id,
            loc_id=loc_id,
            marketability=marketability,
            model_year=model_year,
            date_in_service=date_in_service,
            asset_typ=asset_typ,
            rcr_id=rcr_id,
            ref=ref,
            date_prev=date_prev,
            date_expire=date_expire,
            date_next=date_next,
            monthly=monthly,
            xref=xref,
            active=active,
        )

        return amortization_expense_result

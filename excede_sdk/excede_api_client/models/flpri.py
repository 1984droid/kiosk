from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="FLPRI")


@_attrs_define
class FLPRI:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    fuel_itm: None | str | Unset = UNSET
    amt_price: float | Unset = UNSET
    mthd_markup: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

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

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        fuel_itm: None | str | Unset
        if isinstance(self.fuel_itm, Unset):
            fuel_itm = UNSET
        else:
            fuel_itm = self.fuel_itm

        amt_price = self.amt_price

        mthd_markup = self.mthd_markup

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if fuel_itm is not UNSET:
            field_dict["FuelItm"] = fuel_itm
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if mthd_markup is not UNSET:
            field_dict["MthdMarkup"] = mthd_markup
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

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

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_fuel_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fuel_itm = _parse_fuel_itm(d.pop("FuelItm", UNSET))

        amt_price = d.pop("AmtPrice", UNSET)

        mthd_markup = d.pop("MthdMarkup", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        flpri = cls(
            id=id,
            brn_id=brn_id,
            cus_id=cus_id,
            unt_id=unt_id,
            fuel_itm=fuel_itm,
            amt_price=amt_price,
            mthd_markup=mthd_markup,
            ts=ts,
        )

        return flpri

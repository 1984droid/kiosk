from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHPRI")


@_attrs_define
class VHPRI:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    condition: int | Unset = UNSET
    model_nbr: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    fea: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    formula_price: None | str | Unset = UNSET
    formula_rebate: None | str | Unset = UNSET
    formula_holdback: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    date_applied: datetime.datetime | Unset = UNSET
    date_expire: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        condition = self.condition

        model_nbr: None | str | Unset
        if isinstance(self.model_nbr, Unset):
            model_nbr = UNSET
        else:
            model_nbr = self.model_nbr

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        fea: None | str | Unset
        if isinstance(self.fea, Unset):
            fea = UNSET
        else:
            fea = self.fea

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        formula_price: None | str | Unset
        if isinstance(self.formula_price, Unset):
            formula_price = UNSET
        else:
            formula_price = self.formula_price

        formula_rebate: None | str | Unset
        if isinstance(self.formula_rebate, Unset):
            formula_rebate = UNSET
        else:
            formula_rebate = self.formula_rebate

        formula_holdback: None | str | Unset
        if isinstance(self.formula_holdback, Unset):
            formula_holdback = UNSET
        else:
            formula_holdback = self.formula_holdback

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        date_applied: str | Unset = UNSET
        if not isinstance(self.date_applied, Unset):
            date_applied = self.date_applied.isoformat()

        date_expire: str | Unset = UNSET
        if not isinstance(self.date_expire, Unset):
            date_expire = self.date_expire.isoformat()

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
        if condition is not UNSET:
            field_dict["Condition"] = condition
        if model_nbr is not UNSET:
            field_dict["ModelNbr"] = model_nbr
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if fea is not UNSET:
            field_dict["Fea"] = fea
        if des is not UNSET:
            field_dict["Des"] = des
        if formula_price is not UNSET:
            field_dict["FormulaPrice"] = formula_price
        if formula_rebate is not UNSET:
            field_dict["FormulaRebate"] = formula_rebate
        if formula_holdback is not UNSET:
            field_dict["FormulaHoldback"] = formula_holdback
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if date_applied is not UNSET:
            field_dict["DateApplied"] = date_applied
        if date_expire is not UNSET:
            field_dict["DateExpire"] = date_expire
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

        condition = d.pop("Condition", UNSET)

        def _parse_model_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_nbr = _parse_model_nbr(d.pop("ModelNbr", UNSET))

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

        def _parse_fea(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fea = _parse_fea(d.pop("Fea", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_formula_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_price = _parse_formula_price(d.pop("FormulaPrice", UNSET))

        def _parse_formula_rebate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_rebate = _parse_formula_rebate(d.pop("FormulaRebate", UNSET))

        def _parse_formula_holdback(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula_holdback = _parse_formula_holdback(d.pop("FormulaHoldback", UNSET))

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

        _date_applied = d.pop("DateApplied", UNSET)
        date_applied: datetime.datetime | Unset
        if isinstance(_date_applied, Unset):
            date_applied = UNSET
        else:
            date_applied = isoparse(_date_applied)

        _date_expire = d.pop("DateExpire", UNSET)
        date_expire: datetime.datetime | Unset
        if isinstance(_date_expire, Unset):
            date_expire = UNSET
        else:
            date_expire = isoparse(_date_expire)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhpri = cls(
            id=id,
            brn_id=brn_id,
            condition=condition,
            model_nbr=model_nbr,
            vin=vin,
            fea=fea,
            des=des,
            formula_price=formula_price,
            formula_rebate=formula_rebate,
            formula_holdback=formula_holdback,
            date_create=date_create,
            date_update=date_update,
            date_applied=date_applied,
            date_expire=date_expire,
            ts=ts,
        )

        return vhpri

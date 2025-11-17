from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPILRCODPRIMTX")


@_attrs_define
class PSAPILRCODPRIMTX:
    cod_id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    itm_typ: int | None | Unset = UNSET
    map_typ: int | None | Unset = UNSET
    map_typ_des: None | str | Unset = UNSET
    amt_price: float | None | Unset = UNSET
    amt_cost: float | None | Unset = UNSET
    tax_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cod_id: None | str | Unset
        if isinstance(self.cod_id, Unset):
            cod_id = UNSET
        else:
            cod_id = self.cod_id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        itm_typ: int | None | Unset
        if isinstance(self.itm_typ, Unset):
            itm_typ = UNSET
        else:
            itm_typ = self.itm_typ

        map_typ: int | None | Unset
        if isinstance(self.map_typ, Unset):
            map_typ = UNSET
        else:
            map_typ = self.map_typ

        map_typ_des: None | str | Unset
        if isinstance(self.map_typ_des, Unset):
            map_typ_des = UNSET
        else:
            map_typ_des = self.map_typ_des

        amt_price: float | None | Unset
        if isinstance(self.amt_price, Unset):
            amt_price = UNSET
        else:
            amt_price = self.amt_price

        amt_cost: float | None | Unset
        if isinstance(self.amt_cost, Unset):
            amt_cost = UNSET
        else:
            amt_cost = self.amt_cost

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if cod_id is not UNSET:
            field_dict["CodId"] = cod_id
        if des is not UNSET:
            field_dict["Des"] = des
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if map_typ is not UNSET:
            field_dict["MapTyp"] = map_typ
        if map_typ_des is not UNSET:
            field_dict["MapTypDes"] = map_typ_des
        if amt_price is not UNSET:
            field_dict["AmtPrice"] = amt_price
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cod_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cod_id = _parse_cod_id(d.pop("CodId", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_itm_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        itm_typ = _parse_itm_typ(d.pop("ItmTyp", UNSET))

        def _parse_map_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        map_typ = _parse_map_typ(d.pop("MapTyp", UNSET))

        def _parse_map_typ_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        map_typ_des = _parse_map_typ_des(d.pop("MapTypDes", UNSET))

        def _parse_amt_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_price = _parse_amt_price(d.pop("AmtPrice", UNSET))

        def _parse_amt_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_cost = _parse_amt_cost(d.pop("AmtCost", UNSET))

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        psapilrcodprimtx = cls(
            cod_id=cod_id,
            des=des,
            itm_typ=itm_typ,
            map_typ=map_typ,
            map_typ_des=map_typ_des,
            amt_price=amt_price,
            amt_cost=amt_cost,
            tax_id=tax_id,
        )

        return psapilrcodprimtx

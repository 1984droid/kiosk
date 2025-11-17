from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LRCODPRI")


@_attrs_define
class LRCODPRI:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    typ_id: None | str | Unset = UNSET
    cod_id: None | str | Unset = UNSET
    formula: None | str | Unset = UNSET
    amt_cost: float | Unset = UNSET
    cost_reqd: int | Unset = UNSET
    cur_exch: int | Unset = UNSET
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

        typ_id: None | str | Unset
        if isinstance(self.typ_id, Unset):
            typ_id = UNSET
        else:
            typ_id = self.typ_id

        cod_id: None | str | Unset
        if isinstance(self.cod_id, Unset):
            cod_id = UNSET
        else:
            cod_id = self.cod_id

        formula: None | str | Unset
        if isinstance(self.formula, Unset):
            formula = UNSET
        else:
            formula = self.formula

        amt_cost = self.amt_cost

        cost_reqd = self.cost_reqd

        cur_exch = self.cur_exch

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
        if typ_id is not UNSET:
            field_dict["TypId"] = typ_id
        if cod_id is not UNSET:
            field_dict["CodId"] = cod_id
        if formula is not UNSET:
            field_dict["Formula"] = formula
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if cost_reqd is not UNSET:
            field_dict["CostReqd"] = cost_reqd
        if cur_exch is not UNSET:
            field_dict["CurExch"] = cur_exch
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

        def _parse_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ_id = _parse_typ_id(d.pop("TypId", UNSET))

        def _parse_cod_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cod_id = _parse_cod_id(d.pop("CodId", UNSET))

        def _parse_formula(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula = _parse_formula(d.pop("Formula", UNSET))

        amt_cost = d.pop("AmtCost", UNSET)

        cost_reqd = d.pop("CostReqd", UNSET)

        cur_exch = d.pop("CurExch", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        lrcodpri = cls(
            id=id,
            brn_id=brn_id,
            cus_id=cus_id,
            typ_id=typ_id,
            cod_id=cod_id,
            formula=formula,
            amt_cost=amt_cost,
            cost_reqd=cost_reqd,
            cur_exch=cur_exch,
            ts=ts,
        )

        return lrcodpri

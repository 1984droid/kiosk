from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVCHGPRI")


@_attrs_define
class SVCHGPRI:
    id: int | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    shop_supplies_pct: float | Unset = UNSET
    shop_supplies_based_on: int | Unset = UNSET
    shop_supplies_amt_min: float | Unset = UNSET
    shop_supplies_amt_max: float | Unset = UNSET
    diagnostic_pct: float | Unset = UNSET
    diagnostic_based_on: int | Unset = UNSET
    diagnostic_amt_min: float | Unset = UNSET
    diagnostic_amt_max: float | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        shop_supplies_pct = self.shop_supplies_pct

        shop_supplies_based_on = self.shop_supplies_based_on

        shop_supplies_amt_min = self.shop_supplies_amt_min

        shop_supplies_amt_max = self.shop_supplies_amt_max

        diagnostic_pct = self.diagnostic_pct

        diagnostic_based_on = self.diagnostic_based_on

        diagnostic_amt_min = self.diagnostic_amt_min

        diagnostic_amt_max = self.diagnostic_amt_max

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
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if shop_supplies_pct is not UNSET:
            field_dict["ShopSuppliesPct"] = shop_supplies_pct
        if shop_supplies_based_on is not UNSET:
            field_dict["ShopSuppliesBasedOn"] = shop_supplies_based_on
        if shop_supplies_amt_min is not UNSET:
            field_dict["ShopSuppliesAmtMin"] = shop_supplies_amt_min
        if shop_supplies_amt_max is not UNSET:
            field_dict["ShopSuppliesAmtMax"] = shop_supplies_amt_max
        if diagnostic_pct is not UNSET:
            field_dict["DiagnosticPct"] = diagnostic_pct
        if diagnostic_based_on is not UNSET:
            field_dict["DiagnosticBasedOn"] = diagnostic_based_on
        if diagnostic_amt_min is not UNSET:
            field_dict["DiagnosticAmtMin"] = diagnostic_amt_min
        if diagnostic_amt_max is not UNSET:
            field_dict["DiagnosticAmtMax"] = diagnostic_amt_max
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

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        shop_supplies_pct = d.pop("ShopSuppliesPct", UNSET)

        shop_supplies_based_on = d.pop("ShopSuppliesBasedOn", UNSET)

        shop_supplies_amt_min = d.pop("ShopSuppliesAmtMin", UNSET)

        shop_supplies_amt_max = d.pop("ShopSuppliesAmtMax", UNSET)

        diagnostic_pct = d.pop("DiagnosticPct", UNSET)

        diagnostic_based_on = d.pop("DiagnosticBasedOn", UNSET)

        diagnostic_amt_min = d.pop("DiagnosticAmtMin", UNSET)

        diagnostic_amt_max = d.pop("DiagnosticAmtMax", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svchgpri = cls(
            id=id,
            cus_id=cus_id,
            sls_typ_id=sls_typ_id,
            shop_supplies_pct=shop_supplies_pct,
            shop_supplies_based_on=shop_supplies_based_on,
            shop_supplies_amt_min=shop_supplies_amt_min,
            shop_supplies_amt_max=shop_supplies_amt_max,
            diagnostic_pct=diagnostic_pct,
            diagnostic_based_on=diagnostic_based_on,
            diagnostic_amt_min=diagnostic_amt_min,
            diagnostic_amt_max=diagnostic_amt_max,
            ts=ts,
        )

        return svchgpri

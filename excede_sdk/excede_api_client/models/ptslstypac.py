from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTSLSTYPAC")


@_attrs_define
class PTSLSTYPAC:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    sls_typ_id: None | str | Unset = UNSET
    taxable: int | Unset = UNSET
    itm_typ: int | Unset = UNSET
    ac_itm: None | str | Unset = UNSET
    mca_id_sales: None | str | Unset = UNSET
    mca_id_cos: None | str | Unset = UNSET
    mca_id_expense: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        sls_typ_id: None | str | Unset
        if isinstance(self.sls_typ_id, Unset):
            sls_typ_id = UNSET
        else:
            sls_typ_id = self.sls_typ_id

        taxable = self.taxable

        itm_typ = self.itm_typ

        ac_itm: None | str | Unset
        if isinstance(self.ac_itm, Unset):
            ac_itm = UNSET
        else:
            ac_itm = self.ac_itm

        mca_id_sales: None | str | Unset
        if isinstance(self.mca_id_sales, Unset):
            mca_id_sales = UNSET
        else:
            mca_id_sales = self.mca_id_sales

        mca_id_cos: None | str | Unset
        if isinstance(self.mca_id_cos, Unset):
            mca_id_cos = UNSET
        else:
            mca_id_cos = self.mca_id_cos

        mca_id_expense: None | str | Unset
        if isinstance(self.mca_id_expense, Unset):
            mca_id_expense = UNSET
        else:
            mca_id_expense = self.mca_id_expense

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
        if sls_typ_id is not UNSET:
            field_dict["SlsTypId"] = sls_typ_id
        if taxable is not UNSET:
            field_dict["Taxable"] = taxable
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if ac_itm is not UNSET:
            field_dict["AcItm"] = ac_itm
        if mca_id_sales is not UNSET:
            field_dict["McaIdSales"] = mca_id_sales
        if mca_id_cos is not UNSET:
            field_dict["McaIdCos"] = mca_id_cos
        if mca_id_expense is not UNSET:
            field_dict["McaIdExpense"] = mca_id_expense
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

        def _parse_sls_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_typ_id = _parse_sls_typ_id(d.pop("SlsTypId", UNSET))

        taxable = d.pop("Taxable", UNSET)

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_ac_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_itm = _parse_ac_itm(d.pop("AcItm", UNSET))

        def _parse_mca_id_sales(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_sales = _parse_mca_id_sales(d.pop("McaIdSales", UNSET))

        def _parse_mca_id_cos(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_cos = _parse_mca_id_cos(d.pop("McaIdCos", UNSET))

        def _parse_mca_id_expense(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_expense = _parse_mca_id_expense(d.pop("McaIdExpense", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptslstypac = cls(
            id=id,
            brn_id=brn_id,
            sls_typ_id=sls_typ_id,
            taxable=taxable,
            itm_typ=itm_typ,
            ac_itm=ac_itm,
            mca_id_sales=mca_id_sales,
            mca_id_cos=mca_id_cos,
            mca_id_expense=mca_id_expense,
            ts=ts,
        )

        return ptslstypac

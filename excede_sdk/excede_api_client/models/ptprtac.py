from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTPRTAC")


@_attrs_define
class PTPRTAC:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    src_id: None | str | Unset = UNSET
    ac_itm: None | str | Unset = UNSET
    mca_id_inventory: None | str | Unset = UNSET
    mca_id_variance_qty: None | str | Unset = UNSET
    mca_id_non_inventory: None | str | Unset = UNSET
    mca_id_core_charge: None | str | Unset = UNSET
    mca_id_core: None | str | Unset = UNSET
    mca_id_freight: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        src_id: None | str | Unset
        if isinstance(self.src_id, Unset):
            src_id = UNSET
        else:
            src_id = self.src_id

        ac_itm: None | str | Unset
        if isinstance(self.ac_itm, Unset):
            ac_itm = UNSET
        else:
            ac_itm = self.ac_itm

        mca_id_inventory: None | str | Unset
        if isinstance(self.mca_id_inventory, Unset):
            mca_id_inventory = UNSET
        else:
            mca_id_inventory = self.mca_id_inventory

        mca_id_variance_qty: None | str | Unset
        if isinstance(self.mca_id_variance_qty, Unset):
            mca_id_variance_qty = UNSET
        else:
            mca_id_variance_qty = self.mca_id_variance_qty

        mca_id_non_inventory: None | str | Unset
        if isinstance(self.mca_id_non_inventory, Unset):
            mca_id_non_inventory = UNSET
        else:
            mca_id_non_inventory = self.mca_id_non_inventory

        mca_id_core_charge: None | str | Unset
        if isinstance(self.mca_id_core_charge, Unset):
            mca_id_core_charge = UNSET
        else:
            mca_id_core_charge = self.mca_id_core_charge

        mca_id_core: None | str | Unset
        if isinstance(self.mca_id_core, Unset):
            mca_id_core = UNSET
        else:
            mca_id_core = self.mca_id_core

        mca_id_freight: None | str | Unset
        if isinstance(self.mca_id_freight, Unset):
            mca_id_freight = UNSET
        else:
            mca_id_freight = self.mca_id_freight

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
        if src_id is not UNSET:
            field_dict["SrcId"] = src_id
        if ac_itm is not UNSET:
            field_dict["AcItm"] = ac_itm
        if mca_id_inventory is not UNSET:
            field_dict["McaIdInventory"] = mca_id_inventory
        if mca_id_variance_qty is not UNSET:
            field_dict["McaIdVarianceQty"] = mca_id_variance_qty
        if mca_id_non_inventory is not UNSET:
            field_dict["McaIdNonInventory"] = mca_id_non_inventory
        if mca_id_core_charge is not UNSET:
            field_dict["McaIdCoreCharge"] = mca_id_core_charge
        if mca_id_core is not UNSET:
            field_dict["McaIdCore"] = mca_id_core
        if mca_id_freight is not UNSET:
            field_dict["McaIdFreight"] = mca_id_freight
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

        def _parse_src_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        src_id = _parse_src_id(d.pop("SrcId", UNSET))

        def _parse_ac_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ac_itm = _parse_ac_itm(d.pop("AcItm", UNSET))

        def _parse_mca_id_inventory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_inventory = _parse_mca_id_inventory(d.pop("McaIdInventory", UNSET))

        def _parse_mca_id_variance_qty(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_variance_qty = _parse_mca_id_variance_qty(d.pop("McaIdVarianceQty", UNSET))

        def _parse_mca_id_non_inventory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_non_inventory = _parse_mca_id_non_inventory(d.pop("McaIdNonInventory", UNSET))

        def _parse_mca_id_core_charge(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_core_charge = _parse_mca_id_core_charge(d.pop("McaIdCoreCharge", UNSET))

        def _parse_mca_id_core(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_core = _parse_mca_id_core(d.pop("McaIdCore", UNSET))

        def _parse_mca_id_freight(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_freight = _parse_mca_id_freight(d.pop("McaIdFreight", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptprtac = cls(
            id=id,
            brn_id=brn_id,
            src_id=src_id,
            ac_itm=ac_itm,
            mca_id_inventory=mca_id_inventory,
            mca_id_variance_qty=mca_id_variance_qty,
            mca_id_non_inventory=mca_id_non_inventory,
            mca_id_core_charge=mca_id_core_charge,
            mca_id_core=mca_id_core,
            mca_id_freight=mca_id_freight,
            ts=ts,
        )

        return ptprtac

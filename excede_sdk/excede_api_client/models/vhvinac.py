from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHVINAC")


@_attrs_define
class VHVINAC:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    condition: int | Unset = UNSET
    typ_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    mca_id_inventory: None | str | Unset = UNSET
    mca_id_rebate: None | str | Unset = UNSET
    mca_id_allowance: None | str | Unset = UNSET
    mca_id_pack_1: None | str | Unset = UNSET
    mca_id_pack_2: None | str | Unset = UNSET
    mca_id_pack_3: None | str | Unset = UNSET
    mca_id_pack_4: None | str | Unset = UNSET
    mca_id_pack_5: None | str | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        condition = self.condition

        typ_id: None | str | Unset
        if isinstance(self.typ_id, Unset):
            typ_id = UNSET
        else:
            typ_id = self.typ_id

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        mca_id_inventory: None | str | Unset
        if isinstance(self.mca_id_inventory, Unset):
            mca_id_inventory = UNSET
        else:
            mca_id_inventory = self.mca_id_inventory

        mca_id_rebate: None | str | Unset
        if isinstance(self.mca_id_rebate, Unset):
            mca_id_rebate = UNSET
        else:
            mca_id_rebate = self.mca_id_rebate

        mca_id_allowance: None | str | Unset
        if isinstance(self.mca_id_allowance, Unset):
            mca_id_allowance = UNSET
        else:
            mca_id_allowance = self.mca_id_allowance

        mca_id_pack_1: None | str | Unset
        if isinstance(self.mca_id_pack_1, Unset):
            mca_id_pack_1 = UNSET
        else:
            mca_id_pack_1 = self.mca_id_pack_1

        mca_id_pack_2: None | str | Unset
        if isinstance(self.mca_id_pack_2, Unset):
            mca_id_pack_2 = UNSET
        else:
            mca_id_pack_2 = self.mca_id_pack_2

        mca_id_pack_3: None | str | Unset
        if isinstance(self.mca_id_pack_3, Unset):
            mca_id_pack_3 = UNSET
        else:
            mca_id_pack_3 = self.mca_id_pack_3

        mca_id_pack_4: None | str | Unset
        if isinstance(self.mca_id_pack_4, Unset):
            mca_id_pack_4 = UNSET
        else:
            mca_id_pack_4 = self.mca_id_pack_4

        mca_id_pack_5: None | str | Unset
        if isinstance(self.mca_id_pack_5, Unset):
            mca_id_pack_5 = UNSET
        else:
            mca_id_pack_5 = self.mca_id_pack_5

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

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
        if typ_id is not UNSET:
            field_dict["TypId"] = typ_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if mca_id_inventory is not UNSET:
            field_dict["McaIdInventory"] = mca_id_inventory
        if mca_id_rebate is not UNSET:
            field_dict["McaIdRebate"] = mca_id_rebate
        if mca_id_allowance is not UNSET:
            field_dict["McaIdAllowance"] = mca_id_allowance
        if mca_id_pack_1 is not UNSET:
            field_dict["McaIdPack1"] = mca_id_pack_1
        if mca_id_pack_2 is not UNSET:
            field_dict["McaIdPack2"] = mca_id_pack_2
        if mca_id_pack_3 is not UNSET:
            field_dict["McaIdPack3"] = mca_id_pack_3
        if mca_id_pack_4 is not UNSET:
            field_dict["McaIdPack4"] = mca_id_pack_4
        if mca_id_pack_5 is not UNSET:
            field_dict["McaIdPack5"] = mca_id_pack_5
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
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

        def _parse_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ_id = _parse_typ_id(d.pop("TypId", UNSET))

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

        def _parse_mca_id_inventory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_inventory = _parse_mca_id_inventory(d.pop("McaIdInventory", UNSET))

        def _parse_mca_id_rebate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_rebate = _parse_mca_id_rebate(d.pop("McaIdRebate", UNSET))

        def _parse_mca_id_allowance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_allowance = _parse_mca_id_allowance(d.pop("McaIdAllowance", UNSET))

        def _parse_mca_id_pack_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_pack_1 = _parse_mca_id_pack_1(d.pop("McaIdPack1", UNSET))

        def _parse_mca_id_pack_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_pack_2 = _parse_mca_id_pack_2(d.pop("McaIdPack2", UNSET))

        def _parse_mca_id_pack_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_pack_3 = _parse_mca_id_pack_3(d.pop("McaIdPack3", UNSET))

        def _parse_mca_id_pack_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_pack_4 = _parse_mca_id_pack_4(d.pop("McaIdPack4", UNSET))

        def _parse_mca_id_pack_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_pack_5 = _parse_mca_id_pack_5(d.pop("McaIdPack5", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        vhvinac = cls(
            id=id,
            brn_id=brn_id,
            condition=condition,
            typ_id=typ_id,
            vin=vin,
            mca_id_inventory=mca_id_inventory,
            mca_id_rebate=mca_id_rebate,
            mca_id_allowance=mca_id_allowance,
            mca_id_pack_1=mca_id_pack_1,
            mca_id_pack_2=mca_id_pack_2,
            mca_id_pack_3=mca_id_pack_3,
            mca_id_pack_4=mca_id_pack_4,
            mca_id_pack_5=mca_id_pack_5,
            cus_id=cus_id,
            ts=ts,
        )

        return vhvinac

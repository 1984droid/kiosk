from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTPURTYP")


@_attrs_define
class PTPURTYP:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    pur_typ: int | Unset = UNSET
    lead_days: int | Unset = UNSET
    shp_id: None | str | Unset = UNSET
    cost_opt: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        pur_typ = self.pur_typ

        lead_days = self.lead_days

        shp_id: None | str | Unset
        if isinstance(self.shp_id, Unset):
            shp_id = UNSET
        else:
            shp_id = self.shp_id

        cost_opt = self.cost_opt

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if des is not UNSET:
            field_dict["Des"] = des
        if pur_typ is not UNSET:
            field_dict["PurTyp"] = pur_typ
        if lead_days is not UNSET:
            field_dict["LeadDays"] = lead_days
        if shp_id is not UNSET:
            field_dict["ShpId"] = shp_id
        if cost_opt is not UNSET:
            field_dict["CostOpt"] = cost_opt
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        pur_typ = d.pop("PurTyp", UNSET)

        lead_days = d.pop("LeadDays", UNSET)

        def _parse_shp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shp_id = _parse_shp_id(d.pop("ShpId", UNSET))

        cost_opt = d.pop("CostOpt", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        ptpurtyp = cls(
            id=id,
            des=des,
            pur_typ=pur_typ,
            lead_days=lead_days,
            shp_id=shp_id,
            cost_opt=cost_opt,
            ts=ts,
        )

        return ptpurtyp

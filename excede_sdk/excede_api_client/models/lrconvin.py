from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="LRCONVIN")


@_attrs_define
class LRCONVIN:
    con_id: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    itm_typ: int | Unset = UNSET
    unt_id_lse: None | str | Unset = UNSET
    odom_out: int | Unset = UNSET
    hrs_engine_out: int | Unset = UNSET
    hrs_reefer_out: int | Unset = UNSET
    hrs_standby_out: int | Unset = UNSET
    hrs_pto_out: int | Unset = UNSET
    hrs_apu_out: int | Unset = UNSET
    hrs_other_out: int | Unset = UNSET
    lvl_fuel_out: int | Unset = UNSET
    lvl_def_out: int | Unset = UNSET
    lvl_fuel_in: int | Unset = UNSET
    lvl_def_in: int | Unset = UNSET
    amt_price_fuel: float | Unset = UNSET
    amt_price_def: float | Unset = UNSET
    aquire_mthd: None | str | Unset = UNSET
    area: None | str | Unset = UNSET
    commodity: None | str | Unset = UNSET
    haz_mat: int | Unset = UNSET
    special_equipment: None | str | Unset = UNSET
    ref: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        con_id: None | str | Unset
        if isinstance(self.con_id, Unset):
            con_id = UNSET
        else:
            con_id = self.con_id

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        itm_typ = self.itm_typ

        unt_id_lse: None | str | Unset
        if isinstance(self.unt_id_lse, Unset):
            unt_id_lse = UNSET
        else:
            unt_id_lse = self.unt_id_lse

        odom_out = self.odom_out

        hrs_engine_out = self.hrs_engine_out

        hrs_reefer_out = self.hrs_reefer_out

        hrs_standby_out = self.hrs_standby_out

        hrs_pto_out = self.hrs_pto_out

        hrs_apu_out = self.hrs_apu_out

        hrs_other_out = self.hrs_other_out

        lvl_fuel_out = self.lvl_fuel_out

        lvl_def_out = self.lvl_def_out

        lvl_fuel_in = self.lvl_fuel_in

        lvl_def_in = self.lvl_def_in

        amt_price_fuel = self.amt_price_fuel

        amt_price_def = self.amt_price_def

        aquire_mthd: None | str | Unset
        if isinstance(self.aquire_mthd, Unset):
            aquire_mthd = UNSET
        else:
            aquire_mthd = self.aquire_mthd

        area: None | str | Unset
        if isinstance(self.area, Unset):
            area = UNSET
        else:
            area = self.area

        commodity: None | str | Unset
        if isinstance(self.commodity, Unset):
            commodity = UNSET
        else:
            commodity = self.commodity

        haz_mat = self.haz_mat

        special_equipment: None | str | Unset
        if isinstance(self.special_equipment, Unset):
            special_equipment = UNSET
        else:
            special_equipment = self.special_equipment

        ref: None | str | Unset
        if isinstance(self.ref, Unset):
            ref = UNSET
        else:
            ref = self.ref

        count_items = self.count_items

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if con_id is not UNSET:
            field_dict["ConId"] = con_id
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if itm_typ is not UNSET:
            field_dict["ItmTyp"] = itm_typ
        if unt_id_lse is not UNSET:
            field_dict["UntIdLse"] = unt_id_lse
        if odom_out is not UNSET:
            field_dict["OdomOut"] = odom_out
        if hrs_engine_out is not UNSET:
            field_dict["HrsEngineOut"] = hrs_engine_out
        if hrs_reefer_out is not UNSET:
            field_dict["HrsReeferOut"] = hrs_reefer_out
        if hrs_standby_out is not UNSET:
            field_dict["HrsStandbyOut"] = hrs_standby_out
        if hrs_pto_out is not UNSET:
            field_dict["HrsPTOOut"] = hrs_pto_out
        if hrs_apu_out is not UNSET:
            field_dict["HrsAPUOut"] = hrs_apu_out
        if hrs_other_out is not UNSET:
            field_dict["HrsOtherOut"] = hrs_other_out
        if lvl_fuel_out is not UNSET:
            field_dict["LvlFuelOut"] = lvl_fuel_out
        if lvl_def_out is not UNSET:
            field_dict["LvlDEFOut"] = lvl_def_out
        if lvl_fuel_in is not UNSET:
            field_dict["LvlFuelIn"] = lvl_fuel_in
        if lvl_def_in is not UNSET:
            field_dict["LvlDEFIn"] = lvl_def_in
        if amt_price_fuel is not UNSET:
            field_dict["AmtPriceFuel"] = amt_price_fuel
        if amt_price_def is not UNSET:
            field_dict["AmtPriceDEF"] = amt_price_def
        if aquire_mthd is not UNSET:
            field_dict["AquireMthd"] = aquire_mthd
        if area is not UNSET:
            field_dict["Area"] = area
        if commodity is not UNSET:
            field_dict["Commodity"] = commodity
        if haz_mat is not UNSET:
            field_dict["HazMat"] = haz_mat
        if special_equipment is not UNSET:
            field_dict["SpecialEquipment"] = special_equipment
        if ref is not UNSET:
            field_dict["Ref"] = ref
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_con_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_id = _parse_con_id(d.pop("ConId", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        itm_typ = d.pop("ItmTyp", UNSET)

        def _parse_unt_id_lse(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id_lse = _parse_unt_id_lse(d.pop("UntIdLse", UNSET))

        odom_out = d.pop("OdomOut", UNSET)

        hrs_engine_out = d.pop("HrsEngineOut", UNSET)

        hrs_reefer_out = d.pop("HrsReeferOut", UNSET)

        hrs_standby_out = d.pop("HrsStandbyOut", UNSET)

        hrs_pto_out = d.pop("HrsPTOOut", UNSET)

        hrs_apu_out = d.pop("HrsAPUOut", UNSET)

        hrs_other_out = d.pop("HrsOtherOut", UNSET)

        lvl_fuel_out = d.pop("LvlFuelOut", UNSET)

        lvl_def_out = d.pop("LvlDEFOut", UNSET)

        lvl_fuel_in = d.pop("LvlFuelIn", UNSET)

        lvl_def_in = d.pop("LvlDEFIn", UNSET)

        amt_price_fuel = d.pop("AmtPriceFuel", UNSET)

        amt_price_def = d.pop("AmtPriceDEF", UNSET)

        def _parse_aquire_mthd(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        aquire_mthd = _parse_aquire_mthd(d.pop("AquireMthd", UNSET))

        def _parse_area(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        area = _parse_area(d.pop("Area", UNSET))

        def _parse_commodity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commodity = _parse_commodity(d.pop("Commodity", UNSET))

        haz_mat = d.pop("HazMat", UNSET)

        def _parse_special_equipment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        special_equipment = _parse_special_equipment(d.pop("SpecialEquipment", UNSET))

        def _parse_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ref = _parse_ref(d.pop("Ref", UNSET))

        count_items = d.pop("CountItems", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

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

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        lrconvin = cls(
            con_id=con_id,
            unt_id=unt_id,
            itm_typ=itm_typ,
            unt_id_lse=unt_id_lse,
            odom_out=odom_out,
            hrs_engine_out=hrs_engine_out,
            hrs_reefer_out=hrs_reefer_out,
            hrs_standby_out=hrs_standby_out,
            hrs_pto_out=hrs_pto_out,
            hrs_apu_out=hrs_apu_out,
            hrs_other_out=hrs_other_out,
            lvl_fuel_out=lvl_fuel_out,
            lvl_def_out=lvl_def_out,
            lvl_fuel_in=lvl_fuel_in,
            lvl_def_in=lvl_def_in,
            amt_price_fuel=amt_price_fuel,
            amt_price_def=amt_price_def,
            aquire_mthd=aquire_mthd,
            area=area,
            commodity=commodity,
            haz_mat=haz_mat,
            special_equipment=special_equipment,
            ref=ref,
            count_items=count_items,
            brn_id=brn_id,
            emp_id=emp_id,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return lrconvin

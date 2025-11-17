from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPILRCHGBILSEL")


@_attrs_define
class PSAPILRCHGBILSEL:
    con_id: None | str | Unset = UNSET
    con_typ_id: None | str | Unset = UNSET
    con_typ: int | None | Unset = UNSET
    status: int | None | Unset = UNSET
    date_next: datetime.datetime | None | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    cus_name: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    fleet_unt_id: None | str | Unset = UNSET
    unt_id_lse: None | str | Unset = UNSET
    itm_typ_unt: int | None | Unset = UNSET
    itm_typ_cod: int | None | Unset = UNSET
    cod_id: None | str | Unset = UNSET
    skip: int | None | Unset = UNSET
    default: int | None | Unset = UNSET
    value_last: int | None | Unset = UNSET
    contract_des: None | str | Unset = UNSET
    contract_price: float | None | Unset = UNSET
    contract_cost: float | None | Unset = UNSET
    contract_qty: float | None | Unset = UNSET
    contract_uom: None | str | Unset = UNSET
    contract_tax_id: None | str | Unset = UNSET
    lr_chg_itm_id: int | None | Unset = UNSET
    lr_chg_odom: int | None | Unset = UNSET
    lr_chg_qty: float | None | Unset = UNSET
    lr_chg_price: float | None | Unset = UNSET
    lr_chg_des: None | str | Unset = UNSET
    lr_chg_ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        con_id: None | str | Unset
        if isinstance(self.con_id, Unset):
            con_id = UNSET
        else:
            con_id = self.con_id

        con_typ_id: None | str | Unset
        if isinstance(self.con_typ_id, Unset):
            con_typ_id = UNSET
        else:
            con_typ_id = self.con_typ_id

        con_typ: int | None | Unset
        if isinstance(self.con_typ, Unset):
            con_typ = UNSET
        else:
            con_typ = self.con_typ

        status: int | None | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        date_next: None | str | Unset
        if isinstance(self.date_next, Unset):
            date_next = UNSET
        elif isinstance(self.date_next, datetime.datetime):
            date_next = self.date_next.isoformat()
        else:
            date_next = self.date_next

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        cus_name: None | str | Unset
        if isinstance(self.cus_name, Unset):
            cus_name = UNSET
        else:
            cus_name = self.cus_name

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        fleet_unt_id: None | str | Unset
        if isinstance(self.fleet_unt_id, Unset):
            fleet_unt_id = UNSET
        else:
            fleet_unt_id = self.fleet_unt_id

        unt_id_lse: None | str | Unset
        if isinstance(self.unt_id_lse, Unset):
            unt_id_lse = UNSET
        else:
            unt_id_lse = self.unt_id_lse

        itm_typ_unt: int | None | Unset
        if isinstance(self.itm_typ_unt, Unset):
            itm_typ_unt = UNSET
        else:
            itm_typ_unt = self.itm_typ_unt

        itm_typ_cod: int | None | Unset
        if isinstance(self.itm_typ_cod, Unset):
            itm_typ_cod = UNSET
        else:
            itm_typ_cod = self.itm_typ_cod

        cod_id: None | str | Unset
        if isinstance(self.cod_id, Unset):
            cod_id = UNSET
        else:
            cod_id = self.cod_id

        skip: int | None | Unset
        if isinstance(self.skip, Unset):
            skip = UNSET
        else:
            skip = self.skip

        default: int | None | Unset
        if isinstance(self.default, Unset):
            default = UNSET
        else:
            default = self.default

        value_last: int | None | Unset
        if isinstance(self.value_last, Unset):
            value_last = UNSET
        else:
            value_last = self.value_last

        contract_des: None | str | Unset
        if isinstance(self.contract_des, Unset):
            contract_des = UNSET
        else:
            contract_des = self.contract_des

        contract_price: float | None | Unset
        if isinstance(self.contract_price, Unset):
            contract_price = UNSET
        else:
            contract_price = self.contract_price

        contract_cost: float | None | Unset
        if isinstance(self.contract_cost, Unset):
            contract_cost = UNSET
        else:
            contract_cost = self.contract_cost

        contract_qty: float | None | Unset
        if isinstance(self.contract_qty, Unset):
            contract_qty = UNSET
        else:
            contract_qty = self.contract_qty

        contract_uom: None | str | Unset
        if isinstance(self.contract_uom, Unset):
            contract_uom = UNSET
        else:
            contract_uom = self.contract_uom

        contract_tax_id: None | str | Unset
        if isinstance(self.contract_tax_id, Unset):
            contract_tax_id = UNSET
        else:
            contract_tax_id = self.contract_tax_id

        lr_chg_itm_id: int | None | Unset
        if isinstance(self.lr_chg_itm_id, Unset):
            lr_chg_itm_id = UNSET
        else:
            lr_chg_itm_id = self.lr_chg_itm_id

        lr_chg_odom: int | None | Unset
        if isinstance(self.lr_chg_odom, Unset):
            lr_chg_odom = UNSET
        else:
            lr_chg_odom = self.lr_chg_odom

        lr_chg_qty: float | None | Unset
        if isinstance(self.lr_chg_qty, Unset):
            lr_chg_qty = UNSET
        else:
            lr_chg_qty = self.lr_chg_qty

        lr_chg_price: float | None | Unset
        if isinstance(self.lr_chg_price, Unset):
            lr_chg_price = UNSET
        else:
            lr_chg_price = self.lr_chg_price

        lr_chg_des: None | str | Unset
        if isinstance(self.lr_chg_des, Unset):
            lr_chg_des = UNSET
        else:
            lr_chg_des = self.lr_chg_des

        lr_chg_ts: None | str | Unset
        if isinstance(self.lr_chg_ts, Unset):
            lr_chg_ts = UNSET
        else:
            lr_chg_ts = self.lr_chg_ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if con_id is not UNSET:
            field_dict["ConId"] = con_id
        if con_typ_id is not UNSET:
            field_dict["ConTypId"] = con_typ_id
        if con_typ is not UNSET:
            field_dict["ConTyp"] = con_typ
        if status is not UNSET:
            field_dict["Status"] = status
        if date_next is not UNSET:
            field_dict["DateNext"] = date_next
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if cus_name is not UNSET:
            field_dict["CusName"] = cus_name
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if fleet_unt_id is not UNSET:
            field_dict["FleetUntId"] = fleet_unt_id
        if unt_id_lse is not UNSET:
            field_dict["UntIdLse"] = unt_id_lse
        if itm_typ_unt is not UNSET:
            field_dict["ItmTypUnt"] = itm_typ_unt
        if itm_typ_cod is not UNSET:
            field_dict["ItmTypCod"] = itm_typ_cod
        if cod_id is not UNSET:
            field_dict["CodId"] = cod_id
        if skip is not UNSET:
            field_dict["Skip"] = skip
        if default is not UNSET:
            field_dict["Default"] = default
        if value_last is not UNSET:
            field_dict["ValueLast"] = value_last
        if contract_des is not UNSET:
            field_dict["ContractDes"] = contract_des
        if contract_price is not UNSET:
            field_dict["ContractPrice"] = contract_price
        if contract_cost is not UNSET:
            field_dict["ContractCost"] = contract_cost
        if contract_qty is not UNSET:
            field_dict["ContractQty"] = contract_qty
        if contract_uom is not UNSET:
            field_dict["ContractUom"] = contract_uom
        if contract_tax_id is not UNSET:
            field_dict["ContractTaxId"] = contract_tax_id
        if lr_chg_itm_id is not UNSET:
            field_dict["LrChgItmId"] = lr_chg_itm_id
        if lr_chg_odom is not UNSET:
            field_dict["LrChgOdom"] = lr_chg_odom
        if lr_chg_qty is not UNSET:
            field_dict["LrChgQty"] = lr_chg_qty
        if lr_chg_price is not UNSET:
            field_dict["LrChgPrice"] = lr_chg_price
        if lr_chg_des is not UNSET:
            field_dict["LrChgDes"] = lr_chg_des
        if lr_chg_ts is not UNSET:
            field_dict["LrChgTS"] = lr_chg_ts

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

        def _parse_con_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        con_typ_id = _parse_con_typ_id(d.pop("ConTypId", UNSET))

        def _parse_con_typ(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        con_typ = _parse_con_typ(d.pop("ConTyp", UNSET))

        def _parse_status(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        status = _parse_status(d.pop("Status", UNSET))

        def _parse_date_next(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_next_type_0 = isoparse(data)

                return date_next_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_next = _parse_date_next(d.pop("DateNext", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_cus_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_name = _parse_cus_name(d.pop("CusName", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

        def _parse_fleet_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fleet_unt_id = _parse_fleet_unt_id(d.pop("FleetUntId", UNSET))

        def _parse_unt_id_lse(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id_lse = _parse_unt_id_lse(d.pop("UntIdLse", UNSET))

        def _parse_itm_typ_unt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        itm_typ_unt = _parse_itm_typ_unt(d.pop("ItmTypUnt", UNSET))

        def _parse_itm_typ_cod(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        itm_typ_cod = _parse_itm_typ_cod(d.pop("ItmTypCod", UNSET))

        def _parse_cod_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cod_id = _parse_cod_id(d.pop("CodId", UNSET))

        def _parse_skip(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        skip = _parse_skip(d.pop("Skip", UNSET))

        def _parse_default(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default = _parse_default(d.pop("Default", UNSET))

        def _parse_value_last(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        value_last = _parse_value_last(d.pop("ValueLast", UNSET))

        def _parse_contract_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_des = _parse_contract_des(d.pop("ContractDes", UNSET))

        def _parse_contract_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        contract_price = _parse_contract_price(d.pop("ContractPrice", UNSET))

        def _parse_contract_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        contract_cost = _parse_contract_cost(d.pop("ContractCost", UNSET))

        def _parse_contract_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        contract_qty = _parse_contract_qty(d.pop("ContractQty", UNSET))

        def _parse_contract_uom(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_uom = _parse_contract_uom(d.pop("ContractUom", UNSET))

        def _parse_contract_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_tax_id = _parse_contract_tax_id(d.pop("ContractTaxId", UNSET))

        def _parse_lr_chg_itm_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lr_chg_itm_id = _parse_lr_chg_itm_id(d.pop("LrChgItmId", UNSET))

        def _parse_lr_chg_odom(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lr_chg_odom = _parse_lr_chg_odom(d.pop("LrChgOdom", UNSET))

        def _parse_lr_chg_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        lr_chg_qty = _parse_lr_chg_qty(d.pop("LrChgQty", UNSET))

        def _parse_lr_chg_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        lr_chg_price = _parse_lr_chg_price(d.pop("LrChgPrice", UNSET))

        def _parse_lr_chg_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lr_chg_des = _parse_lr_chg_des(d.pop("LrChgDes", UNSET))

        def _parse_lr_chg_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lr_chg_ts = _parse_lr_chg_ts(d.pop("LrChgTS", UNSET))

        psapilrchgbilsel = cls(
            con_id=con_id,
            con_typ_id=con_typ_id,
            con_typ=con_typ,
            status=status,
            date_next=date_next,
            cus_id=cus_id,
            cus_name=cus_name,
            unt_id=unt_id,
            vin=vin,
            fleet_unt_id=fleet_unt_id,
            unt_id_lse=unt_id_lse,
            itm_typ_unt=itm_typ_unt,
            itm_typ_cod=itm_typ_cod,
            cod_id=cod_id,
            skip=skip,
            default=default,
            value_last=value_last,
            contract_des=contract_des,
            contract_price=contract_price,
            contract_cost=contract_cost,
            contract_qty=contract_qty,
            contract_uom=contract_uom,
            contract_tax_id=contract_tax_id,
            lr_chg_itm_id=lr_chg_itm_id,
            lr_chg_odom=lr_chg_odom,
            lr_chg_qty=lr_chg_qty,
            lr_chg_price=lr_chg_price,
            lr_chg_des=lr_chg_des,
            lr_chg_ts=lr_chg_ts,
        )

        return psapilrchgbilsel

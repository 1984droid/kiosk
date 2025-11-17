from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPIPTPRTPRILIST")


@_attrs_define
class PSAPIPTPRTPRILIST:
    prt_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    src_id: None | str | Unset = UNSET
    ven_prt_id: None | str | Unset = UNSET
    cla_id: None | str | Unset = UNSET
    prt_typ_des: None | str | Unset = UNSET
    prt_des: None | str | Unset = UNSET
    qty_available_brn: float | None | Unset = UNSET
    qty_available_all_brn: float | None | Unset = UNSET
    qty_available_substitiutes: float | None | Unset = UNSET
    qty_ship: float | None | Unset = UNSET
    amt_customer_price: float | None | Unset = UNSET
    core_chg_prt_id: None | str | Unset = UNSET
    core_chg_customer_price: int | None | Unset = UNSET
    other_chg_pt_itm: None | str | Unset = UNSET
    other_chg_amt: float | None | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    suppercession: int | None | Unset = UNSET
    sup_old_prt_id: None | str | Unset = UNSET
    prt_misc_1: None | str | Unset = UNSET
    prt_misc_2: None | str | Unset = UNSET
    prt_misc_3: None | str | Unset = UNSET
    prt_misc_4: None | str | Unset = UNSET
    prt_misc_5: None | str | Unset = UNSET
    tap_misc_1: None | str | Unset = UNSET
    tap_misc_2: None | str | Unset = UNSET
    tap_misc_3: None | str | Unset = UNSET
    tap_misc_4: None | str | Unset = UNSET
    tap_misc_5: None | str | Unset = UNSET
    tap_misc_6: None | str | Unset = UNSET
    tap_misc_7: None | str | Unset = UNSET
    tap_misc_8: None | str | Unset = UNSET
    tap_misc_9: None | str | Unset = UNSET
    tap_misc_10: None | str | Unset = UNSET
    sake_pkg_mul: float | None | Unset = UNSET
    qty_ship_request: float | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        prt_id: None | str | Unset
        if isinstance(self.prt_id, Unset):
            prt_id = UNSET
        else:
            prt_id = self.prt_id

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

        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        cla_id: None | str | Unset
        if isinstance(self.cla_id, Unset):
            cla_id = UNSET
        else:
            cla_id = self.cla_id

        prt_typ_des: None | str | Unset
        if isinstance(self.prt_typ_des, Unset):
            prt_typ_des = UNSET
        else:
            prt_typ_des = self.prt_typ_des

        prt_des: None | str | Unset
        if isinstance(self.prt_des, Unset):
            prt_des = UNSET
        else:
            prt_des = self.prt_des

        qty_available_brn: float | None | Unset
        if isinstance(self.qty_available_brn, Unset):
            qty_available_brn = UNSET
        else:
            qty_available_brn = self.qty_available_brn

        qty_available_all_brn: float | None | Unset
        if isinstance(self.qty_available_all_brn, Unset):
            qty_available_all_brn = UNSET
        else:
            qty_available_all_brn = self.qty_available_all_brn

        qty_available_substitiutes: float | None | Unset
        if isinstance(self.qty_available_substitiutes, Unset):
            qty_available_substitiutes = UNSET
        else:
            qty_available_substitiutes = self.qty_available_substitiutes

        qty_ship: float | None | Unset
        if isinstance(self.qty_ship, Unset):
            qty_ship = UNSET
        else:
            qty_ship = self.qty_ship

        amt_customer_price: float | None | Unset
        if isinstance(self.amt_customer_price, Unset):
            amt_customer_price = UNSET
        else:
            amt_customer_price = self.amt_customer_price

        core_chg_prt_id: None | str | Unset
        if isinstance(self.core_chg_prt_id, Unset):
            core_chg_prt_id = UNSET
        else:
            core_chg_prt_id = self.core_chg_prt_id

        core_chg_customer_price: int | None | Unset
        if isinstance(self.core_chg_customer_price, Unset):
            core_chg_customer_price = UNSET
        else:
            core_chg_customer_price = self.core_chg_customer_price

        other_chg_pt_itm: None | str | Unset
        if isinstance(self.other_chg_pt_itm, Unset):
            other_chg_pt_itm = UNSET
        else:
            other_chg_pt_itm = self.other_chg_pt_itm

        other_chg_amt: float | None | Unset
        if isinstance(self.other_chg_amt, Unset):
            other_chg_amt = UNSET
        else:
            other_chg_amt = self.other_chg_amt

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        suppercession: int | None | Unset
        if isinstance(self.suppercession, Unset):
            suppercession = UNSET
        else:
            suppercession = self.suppercession

        sup_old_prt_id: None | str | Unset
        if isinstance(self.sup_old_prt_id, Unset):
            sup_old_prt_id = UNSET
        else:
            sup_old_prt_id = self.sup_old_prt_id

        prt_misc_1: None | str | Unset
        if isinstance(self.prt_misc_1, Unset):
            prt_misc_1 = UNSET
        else:
            prt_misc_1 = self.prt_misc_1

        prt_misc_2: None | str | Unset
        if isinstance(self.prt_misc_2, Unset):
            prt_misc_2 = UNSET
        else:
            prt_misc_2 = self.prt_misc_2

        prt_misc_3: None | str | Unset
        if isinstance(self.prt_misc_3, Unset):
            prt_misc_3 = UNSET
        else:
            prt_misc_3 = self.prt_misc_3

        prt_misc_4: None | str | Unset
        if isinstance(self.prt_misc_4, Unset):
            prt_misc_4 = UNSET
        else:
            prt_misc_4 = self.prt_misc_4

        prt_misc_5: None | str | Unset
        if isinstance(self.prt_misc_5, Unset):
            prt_misc_5 = UNSET
        else:
            prt_misc_5 = self.prt_misc_5

        tap_misc_1: None | str | Unset
        if isinstance(self.tap_misc_1, Unset):
            tap_misc_1 = UNSET
        else:
            tap_misc_1 = self.tap_misc_1

        tap_misc_2: None | str | Unset
        if isinstance(self.tap_misc_2, Unset):
            tap_misc_2 = UNSET
        else:
            tap_misc_2 = self.tap_misc_2

        tap_misc_3: None | str | Unset
        if isinstance(self.tap_misc_3, Unset):
            tap_misc_3 = UNSET
        else:
            tap_misc_3 = self.tap_misc_3

        tap_misc_4: None | str | Unset
        if isinstance(self.tap_misc_4, Unset):
            tap_misc_4 = UNSET
        else:
            tap_misc_4 = self.tap_misc_4

        tap_misc_5: None | str | Unset
        if isinstance(self.tap_misc_5, Unset):
            tap_misc_5 = UNSET
        else:
            tap_misc_5 = self.tap_misc_5

        tap_misc_6: None | str | Unset
        if isinstance(self.tap_misc_6, Unset):
            tap_misc_6 = UNSET
        else:
            tap_misc_6 = self.tap_misc_6

        tap_misc_7: None | str | Unset
        if isinstance(self.tap_misc_7, Unset):
            tap_misc_7 = UNSET
        else:
            tap_misc_7 = self.tap_misc_7

        tap_misc_8: None | str | Unset
        if isinstance(self.tap_misc_8, Unset):
            tap_misc_8 = UNSET
        else:
            tap_misc_8 = self.tap_misc_8

        tap_misc_9: None | str | Unset
        if isinstance(self.tap_misc_9, Unset):
            tap_misc_9 = UNSET
        else:
            tap_misc_9 = self.tap_misc_9

        tap_misc_10: None | str | Unset
        if isinstance(self.tap_misc_10, Unset):
            tap_misc_10 = UNSET
        else:
            tap_misc_10 = self.tap_misc_10

        sake_pkg_mul: float | None | Unset
        if isinstance(self.sake_pkg_mul, Unset):
            sake_pkg_mul = UNSET
        else:
            sake_pkg_mul = self.sake_pkg_mul

        qty_ship_request: float | None | Unset
        if isinstance(self.qty_ship_request, Unset):
            qty_ship_request = UNSET
        else:
            qty_ship_request = self.qty_ship_request

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if prt_id is not UNSET:
            field_dict["PrtId"] = prt_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if src_id is not UNSET:
            field_dict["SrcID"] = src_id
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if prt_typ_des is not UNSET:
            field_dict["PrtTypDes"] = prt_typ_des
        if prt_des is not UNSET:
            field_dict["PrtDes"] = prt_des
        if qty_available_brn is not UNSET:
            field_dict["QtyAvailableBrn"] = qty_available_brn
        if qty_available_all_brn is not UNSET:
            field_dict["QtyAvailableAllBrn"] = qty_available_all_brn
        if qty_available_substitiutes is not UNSET:
            field_dict["QtyAvailableSubstitiutes"] = qty_available_substitiutes
        if qty_ship is not UNSET:
            field_dict["QtyShip"] = qty_ship
        if amt_customer_price is not UNSET:
            field_dict["AmtCustomerPrice"] = amt_customer_price
        if core_chg_prt_id is not UNSET:
            field_dict["CoreChgPrtId"] = core_chg_prt_id
        if core_chg_customer_price is not UNSET:
            field_dict["CoreChgCustomerPrice"] = core_chg_customer_price
        if other_chg_pt_itm is not UNSET:
            field_dict["OtherChgPtItm"] = other_chg_pt_itm
        if other_chg_amt is not UNSET:
            field_dict["OtherChgAmt"] = other_chg_amt
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if suppercession is not UNSET:
            field_dict["Suppercession"] = suppercession
        if sup_old_prt_id is not UNSET:
            field_dict["SupOldPrtId"] = sup_old_prt_id
        if prt_misc_1 is not UNSET:
            field_dict["PrtMisc1"] = prt_misc_1
        if prt_misc_2 is not UNSET:
            field_dict["PrtMisc2"] = prt_misc_2
        if prt_misc_3 is not UNSET:
            field_dict["PrtMisc3"] = prt_misc_3
        if prt_misc_4 is not UNSET:
            field_dict["PrtMisc4"] = prt_misc_4
        if prt_misc_5 is not UNSET:
            field_dict["PrtMisc5"] = prt_misc_5
        if tap_misc_1 is not UNSET:
            field_dict["TapMisc1"] = tap_misc_1
        if tap_misc_2 is not UNSET:
            field_dict["TapMisc2"] = tap_misc_2
        if tap_misc_3 is not UNSET:
            field_dict["TapMisc3"] = tap_misc_3
        if tap_misc_4 is not UNSET:
            field_dict["TapMisc4"] = tap_misc_4
        if tap_misc_5 is not UNSET:
            field_dict["TapMisc5"] = tap_misc_5
        if tap_misc_6 is not UNSET:
            field_dict["TapMisc6"] = tap_misc_6
        if tap_misc_7 is not UNSET:
            field_dict["TapMisc7"] = tap_misc_7
        if tap_misc_8 is not UNSET:
            field_dict["TapMisc8"] = tap_misc_8
        if tap_misc_9 is not UNSET:
            field_dict["TapMisc9"] = tap_misc_9
        if tap_misc_10 is not UNSET:
            field_dict["TapMisc10"] = tap_misc_10
        if sake_pkg_mul is not UNSET:
            field_dict["SakePkgMul"] = sake_pkg_mul
        if qty_ship_request is not UNSET:
            field_dict["QtyShipRequest"] = qty_ship_request

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_id = _parse_prt_id(d.pop("PrtId", UNSET))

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

        src_id = _parse_src_id(d.pop("SrcID", UNSET))

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        def _parse_cla_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cla_id = _parse_cla_id(d.pop("ClaId", UNSET))

        def _parse_prt_typ_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_typ_des = _parse_prt_typ_des(d.pop("PrtTypDes", UNSET))

        def _parse_prt_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_des = _parse_prt_des(d.pop("PrtDes", UNSET))

        def _parse_qty_available_brn(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        qty_available_brn = _parse_qty_available_brn(d.pop("QtyAvailableBrn", UNSET))

        def _parse_qty_available_all_brn(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        qty_available_all_brn = _parse_qty_available_all_brn(d.pop("QtyAvailableAllBrn", UNSET))

        def _parse_qty_available_substitiutes(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        qty_available_substitiutes = _parse_qty_available_substitiutes(d.pop("QtyAvailableSubstitiutes", UNSET))

        def _parse_qty_ship(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        qty_ship = _parse_qty_ship(d.pop("QtyShip", UNSET))

        def _parse_amt_customer_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        amt_customer_price = _parse_amt_customer_price(d.pop("AmtCustomerPrice", UNSET))

        def _parse_core_chg_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        core_chg_prt_id = _parse_core_chg_prt_id(d.pop("CoreChgPrtId", UNSET))

        def _parse_core_chg_customer_price(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        core_chg_customer_price = _parse_core_chg_customer_price(d.pop("CoreChgCustomerPrice", UNSET))

        def _parse_other_chg_pt_itm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        other_chg_pt_itm = _parse_other_chg_pt_itm(d.pop("OtherChgPtItm", UNSET))

        def _parse_other_chg_amt(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        other_chg_amt = _parse_other_chg_amt(d.pop("OtherChgAmt", UNSET))

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_suppercession(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        suppercession = _parse_suppercession(d.pop("Suppercession", UNSET))

        def _parse_sup_old_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sup_old_prt_id = _parse_sup_old_prt_id(d.pop("SupOldPrtId", UNSET))

        def _parse_prt_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_1 = _parse_prt_misc_1(d.pop("PrtMisc1", UNSET))

        def _parse_prt_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_2 = _parse_prt_misc_2(d.pop("PrtMisc2", UNSET))

        def _parse_prt_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_3 = _parse_prt_misc_3(d.pop("PrtMisc3", UNSET))

        def _parse_prt_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_4 = _parse_prt_misc_4(d.pop("PrtMisc4", UNSET))

        def _parse_prt_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_misc_5 = _parse_prt_misc_5(d.pop("PrtMisc5", UNSET))

        def _parse_tap_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_1 = _parse_tap_misc_1(d.pop("TapMisc1", UNSET))

        def _parse_tap_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_2 = _parse_tap_misc_2(d.pop("TapMisc2", UNSET))

        def _parse_tap_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_3 = _parse_tap_misc_3(d.pop("TapMisc3", UNSET))

        def _parse_tap_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_4 = _parse_tap_misc_4(d.pop("TapMisc4", UNSET))

        def _parse_tap_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_5 = _parse_tap_misc_5(d.pop("TapMisc5", UNSET))

        def _parse_tap_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_6 = _parse_tap_misc_6(d.pop("TapMisc6", UNSET))

        def _parse_tap_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_7 = _parse_tap_misc_7(d.pop("TapMisc7", UNSET))

        def _parse_tap_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_8 = _parse_tap_misc_8(d.pop("TapMisc8", UNSET))

        def _parse_tap_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_9 = _parse_tap_misc_9(d.pop("TapMisc9", UNSET))

        def _parse_tap_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_10 = _parse_tap_misc_10(d.pop("TapMisc10", UNSET))

        def _parse_sake_pkg_mul(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sake_pkg_mul = _parse_sake_pkg_mul(d.pop("SakePkgMul", UNSET))

        def _parse_qty_ship_request(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        qty_ship_request = _parse_qty_ship_request(d.pop("QtyShipRequest", UNSET))

        psapiptprtprilist = cls(
            prt_id=prt_id,
            brn_id=brn_id,
            src_id=src_id,
            ven_prt_id=ven_prt_id,
            cla_id=cla_id,
            prt_typ_des=prt_typ_des,
            prt_des=prt_des,
            qty_available_brn=qty_available_brn,
            qty_available_all_brn=qty_available_all_brn,
            qty_available_substitiutes=qty_available_substitiutes,
            qty_ship=qty_ship,
            amt_customer_price=amt_customer_price,
            core_chg_prt_id=core_chg_prt_id,
            core_chg_customer_price=core_chg_customer_price,
            other_chg_pt_itm=other_chg_pt_itm,
            other_chg_amt=other_chg_amt,
            cus_id=cus_id,
            suppercession=suppercession,
            sup_old_prt_id=sup_old_prt_id,
            prt_misc_1=prt_misc_1,
            prt_misc_2=prt_misc_2,
            prt_misc_3=prt_misc_3,
            prt_misc_4=prt_misc_4,
            prt_misc_5=prt_misc_5,
            tap_misc_1=tap_misc_1,
            tap_misc_2=tap_misc_2,
            tap_misc_3=tap_misc_3,
            tap_misc_4=tap_misc_4,
            tap_misc_5=tap_misc_5,
            tap_misc_6=tap_misc_6,
            tap_misc_7=tap_misc_7,
            tap_misc_8=tap_misc_8,
            tap_misc_9=tap_misc_9,
            tap_misc_10=tap_misc_10,
            sake_pkg_mul=sake_pkg_mul,
            qty_ship_request=qty_ship_request,
        )

        return psapiptprtprilist

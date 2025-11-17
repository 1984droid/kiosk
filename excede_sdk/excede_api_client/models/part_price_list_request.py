from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartPriceListRequest")


@_attrs_define
class PartPriceListRequest:
    cus_id: None | str | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    src_id: None | str | Unset = UNSET
    cla_id: None | str | Unset = UNSET
    type_des: None | str | Unset = UNSET
    prt_des: None | str | Unset = UNSET
    qty_ship: float | None | Unset = UNSET
    ven_prt_id: None | str | Unset = UNSET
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
    prt_misc_1: None | str | Unset = UNSET
    prt_misc_2: None | str | Unset = UNSET
    prt_misc_3: None | str | Unset = UNSET
    prt_misc_4: None | str | Unset = UNSET
    prt_misc_5: None | str | Unset = UNSET
    skip: int | None | Unset = UNSET
    limit: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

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

        cla_id: None | str | Unset
        if isinstance(self.cla_id, Unset):
            cla_id = UNSET
        else:
            cla_id = self.cla_id

        type_des: None | str | Unset
        if isinstance(self.type_des, Unset):
            type_des = UNSET
        else:
            type_des = self.type_des

        prt_des: None | str | Unset
        if isinstance(self.prt_des, Unset):
            prt_des = UNSET
        else:
            prt_des = self.prt_des

        qty_ship: float | None | Unset
        if isinstance(self.qty_ship, Unset):
            qty_ship = UNSET
        else:
            qty_ship = self.qty_ship

        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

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

        skip: int | None | Unset
        if isinstance(self.skip, Unset):
            skip = UNSET
        else:
            skip = self.skip

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if src_id is not UNSET:
            field_dict["SrcId"] = src_id
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if type_des is not UNSET:
            field_dict["TypeDes"] = type_des
        if prt_des is not UNSET:
            field_dict["PrtDes"] = prt_des
        if qty_ship is not UNSET:
            field_dict["QtyShip"] = qty_ship
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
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
        if skip is not UNSET:
            field_dict["Skip"] = skip
        if limit is not UNSET:
            field_dict["Limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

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

        def _parse_cla_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cla_id = _parse_cla_id(d.pop("ClaId", UNSET))

        def _parse_type_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_des = _parse_type_des(d.pop("TypeDes", UNSET))

        def _parse_prt_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prt_des = _parse_prt_des(d.pop("PrtDes", UNSET))

        def _parse_qty_ship(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        qty_ship = _parse_qty_ship(d.pop("QtyShip", UNSET))

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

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

        def _parse_skip(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        skip = _parse_skip(d.pop("Skip", UNSET))

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("Limit", UNSET))

        part_price_list_request = cls(
            cus_id=cus_id,
            brn_id=brn_id,
            src_id=src_id,
            cla_id=cla_id,
            type_des=type_des,
            prt_des=prt_des,
            qty_ship=qty_ship,
            ven_prt_id=ven_prt_id,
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
            prt_misc_1=prt_misc_1,
            prt_misc_2=prt_misc_2,
            prt_misc_3=prt_misc_3,
            prt_misc_4=prt_misc_4,
            prt_misc_5=prt_misc_5,
            skip=skip,
            limit=limit,
        )

        return part_price_list_request

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTTAP")


@_attrs_define
class PTTAP:
    ven_prt_id: None | str | Unset = UNSET
    src_id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    cla_id: None | str | Unset = UNSET
    typ: int | Unset = UNSET
    sequence: int | Unset = UNSET
    order_pkg: int | Unset = UNSET
    amt_cost: float | Unset = UNSET
    amt_cost_2: float | Unset = UNSET
    amt_price_1: float | Unset = UNSET
    amt_price_2: float | Unset = UNSET
    amt_price_3: float | Unset = UNSET
    amt_price_4: float | Unset = UNSET
    amt_price_5: float | Unset = UNSET
    amt_price_6: float | Unset = UNSET
    amt_price_7: float | Unset = UNSET
    amt_price_8: float | Unset = UNSET
    core_ven_prt_id: None | str | Unset = UNSET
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
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    order_pkg_typ: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ven_prt_id: None | str | Unset
        if isinstance(self.ven_prt_id, Unset):
            ven_prt_id = UNSET
        else:
            ven_prt_id = self.ven_prt_id

        src_id: None | str | Unset
        if isinstance(self.src_id, Unset):
            src_id = UNSET
        else:
            src_id = self.src_id

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        cla_id: None | str | Unset
        if isinstance(self.cla_id, Unset):
            cla_id = UNSET
        else:
            cla_id = self.cla_id

        typ = self.typ

        sequence = self.sequence

        order_pkg = self.order_pkg

        amt_cost = self.amt_cost

        amt_cost_2 = self.amt_cost_2

        amt_price_1 = self.amt_price_1

        amt_price_2 = self.amt_price_2

        amt_price_3 = self.amt_price_3

        amt_price_4 = self.amt_price_4

        amt_price_5 = self.amt_price_5

        amt_price_6 = self.amt_price_6

        amt_price_7 = self.amt_price_7

        amt_price_8 = self.amt_price_8

        core_ven_prt_id: None | str | Unset
        if isinstance(self.core_ven_prt_id, Unset):
            core_ven_prt_id = UNSET
        else:
            core_ven_prt_id = self.core_ven_prt_id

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

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        order_pkg_typ = self.order_pkg_typ

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ven_prt_id is not UNSET:
            field_dict["VenPrtId"] = ven_prt_id
        if src_id is not UNSET:
            field_dict["SrcId"] = src_id
        if des is not UNSET:
            field_dict["Des"] = des
        if cla_id is not UNSET:
            field_dict["ClaId"] = cla_id
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if sequence is not UNSET:
            field_dict["Sequence"] = sequence
        if order_pkg is not UNSET:
            field_dict["OrderPkg"] = order_pkg
        if amt_cost is not UNSET:
            field_dict["AmtCost"] = amt_cost
        if amt_cost_2 is not UNSET:
            field_dict["AmtCost2"] = amt_cost_2
        if amt_price_1 is not UNSET:
            field_dict["AmtPrice1"] = amt_price_1
        if amt_price_2 is not UNSET:
            field_dict["AmtPrice2"] = amt_price_2
        if amt_price_3 is not UNSET:
            field_dict["AmtPrice3"] = amt_price_3
        if amt_price_4 is not UNSET:
            field_dict["AmtPrice4"] = amt_price_4
        if amt_price_5 is not UNSET:
            field_dict["AmtPrice5"] = amt_price_5
        if amt_price_6 is not UNSET:
            field_dict["AmtPrice6"] = amt_price_6
        if amt_price_7 is not UNSET:
            field_dict["AmtPrice7"] = amt_price_7
        if amt_price_8 is not UNSET:
            field_dict["AmtPrice8"] = amt_price_8
        if core_ven_prt_id is not UNSET:
            field_dict["CoreVenPrtId"] = core_ven_prt_id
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
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if order_pkg_typ is not UNSET:
            field_dict["OrderPkgTyp"] = order_pkg_typ
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id = _parse_ven_prt_id(d.pop("VenPrtId", UNSET))

        def _parse_src_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        src_id = _parse_src_id(d.pop("SrcId", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_cla_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cla_id = _parse_cla_id(d.pop("ClaId", UNSET))

        typ = d.pop("Typ", UNSET)

        sequence = d.pop("Sequence", UNSET)

        order_pkg = d.pop("OrderPkg", UNSET)

        amt_cost = d.pop("AmtCost", UNSET)

        amt_cost_2 = d.pop("AmtCost2", UNSET)

        amt_price_1 = d.pop("AmtPrice1", UNSET)

        amt_price_2 = d.pop("AmtPrice2", UNSET)

        amt_price_3 = d.pop("AmtPrice3", UNSET)

        amt_price_4 = d.pop("AmtPrice4", UNSET)

        amt_price_5 = d.pop("AmtPrice5", UNSET)

        amt_price_6 = d.pop("AmtPrice6", UNSET)

        amt_price_7 = d.pop("AmtPrice7", UNSET)

        amt_price_8 = d.pop("AmtPrice8", UNSET)

        def _parse_core_ven_prt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        core_ven_prt_id = _parse_core_ven_prt_id(d.pop("CoreVenPrtId", UNSET))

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

        order_pkg_typ = d.pop("OrderPkgTyp", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        pttap = cls(
            ven_prt_id=ven_prt_id,
            src_id=src_id,
            des=des,
            cla_id=cla_id,
            typ=typ,
            sequence=sequence,
            order_pkg=order_pkg,
            amt_cost=amt_cost,
            amt_cost_2=amt_cost_2,
            amt_price_1=amt_price_1,
            amt_price_2=amt_price_2,
            amt_price_3=amt_price_3,
            amt_price_4=amt_price_4,
            amt_price_5=amt_price_5,
            amt_price_6=amt_price_6,
            amt_price_7=amt_price_7,
            amt_price_8=amt_price_8,
            core_ven_prt_id=core_ven_prt_id,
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
            date_create=date_create,
            date_update=date_update,
            order_pkg_typ=order_pkg_typ,
            ts=ts,
        )

        return pttap

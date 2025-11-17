from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PTSRC")


@_attrs_define
class PTSRC:
    id: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    tap_misc_des_1: None | str | Unset = UNSET
    tap_misc_des_2: None | str | Unset = UNSET
    tap_misc_des_3: None | str | Unset = UNSET
    tap_misc_des_4: None | str | Unset = UNSET
    tap_misc_des_5: None | str | Unset = UNSET
    tap_misc_des_6: None | str | Unset = UNSET
    tap_misc_des_7: None | str | Unset = UNSET
    tap_misc_des_8: None | str | Unset = UNSET
    tap_misc_des_9: None | str | Unset = UNSET
    tap_misc_des_10: None | str | Unset = UNSET
    count_items: int | Unset = UNSET
    date_tape: datetime.datetime | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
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

        tap_misc_des_1: None | str | Unset
        if isinstance(self.tap_misc_des_1, Unset):
            tap_misc_des_1 = UNSET
        else:
            tap_misc_des_1 = self.tap_misc_des_1

        tap_misc_des_2: None | str | Unset
        if isinstance(self.tap_misc_des_2, Unset):
            tap_misc_des_2 = UNSET
        else:
            tap_misc_des_2 = self.tap_misc_des_2

        tap_misc_des_3: None | str | Unset
        if isinstance(self.tap_misc_des_3, Unset):
            tap_misc_des_3 = UNSET
        else:
            tap_misc_des_3 = self.tap_misc_des_3

        tap_misc_des_4: None | str | Unset
        if isinstance(self.tap_misc_des_4, Unset):
            tap_misc_des_4 = UNSET
        else:
            tap_misc_des_4 = self.tap_misc_des_4

        tap_misc_des_5: None | str | Unset
        if isinstance(self.tap_misc_des_5, Unset):
            tap_misc_des_5 = UNSET
        else:
            tap_misc_des_5 = self.tap_misc_des_5

        tap_misc_des_6: None | str | Unset
        if isinstance(self.tap_misc_des_6, Unset):
            tap_misc_des_6 = UNSET
        else:
            tap_misc_des_6 = self.tap_misc_des_6

        tap_misc_des_7: None | str | Unset
        if isinstance(self.tap_misc_des_7, Unset):
            tap_misc_des_7 = UNSET
        else:
            tap_misc_des_7 = self.tap_misc_des_7

        tap_misc_des_8: None | str | Unset
        if isinstance(self.tap_misc_des_8, Unset):
            tap_misc_des_8 = UNSET
        else:
            tap_misc_des_8 = self.tap_misc_des_8

        tap_misc_des_9: None | str | Unset
        if isinstance(self.tap_misc_des_9, Unset):
            tap_misc_des_9 = UNSET
        else:
            tap_misc_des_9 = self.tap_misc_des_9

        tap_misc_des_10: None | str | Unset
        if isinstance(self.tap_misc_des_10, Unset):
            tap_misc_des_10 = UNSET
        else:
            tap_misc_des_10 = self.tap_misc_des_10

        count_items = self.count_items

        date_tape: str | Unset = UNSET
        if not isinstance(self.date_tape, Unset):
            date_tape = self.date_tape.isoformat()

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
        if id is not UNSET:
            field_dict["Id"] = id
        if des is not UNSET:
            field_dict["Des"] = des
        if tap_misc_des_1 is not UNSET:
            field_dict["TapMiscDes1"] = tap_misc_des_1
        if tap_misc_des_2 is not UNSET:
            field_dict["TapMiscDes2"] = tap_misc_des_2
        if tap_misc_des_3 is not UNSET:
            field_dict["TapMiscDes3"] = tap_misc_des_3
        if tap_misc_des_4 is not UNSET:
            field_dict["TapMiscDes4"] = tap_misc_des_4
        if tap_misc_des_5 is not UNSET:
            field_dict["TapMiscDes5"] = tap_misc_des_5
        if tap_misc_des_6 is not UNSET:
            field_dict["TapMiscDes6"] = tap_misc_des_6
        if tap_misc_des_7 is not UNSET:
            field_dict["TapMiscDes7"] = tap_misc_des_7
        if tap_misc_des_8 is not UNSET:
            field_dict["TapMiscDes8"] = tap_misc_des_8
        if tap_misc_des_9 is not UNSET:
            field_dict["TapMiscDes9"] = tap_misc_des_9
        if tap_misc_des_10 is not UNSET:
            field_dict["TapMiscDes10"] = tap_misc_des_10
        if count_items is not UNSET:
            field_dict["CountItems"] = count_items
        if date_tape is not UNSET:
            field_dict["DateTape"] = date_tape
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

        def _parse_tap_misc_des_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_1 = _parse_tap_misc_des_1(d.pop("TapMiscDes1", UNSET))

        def _parse_tap_misc_des_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_2 = _parse_tap_misc_des_2(d.pop("TapMiscDes2", UNSET))

        def _parse_tap_misc_des_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_3 = _parse_tap_misc_des_3(d.pop("TapMiscDes3", UNSET))

        def _parse_tap_misc_des_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_4 = _parse_tap_misc_des_4(d.pop("TapMiscDes4", UNSET))

        def _parse_tap_misc_des_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_5 = _parse_tap_misc_des_5(d.pop("TapMiscDes5", UNSET))

        def _parse_tap_misc_des_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_6 = _parse_tap_misc_des_6(d.pop("TapMiscDes6", UNSET))

        def _parse_tap_misc_des_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_7 = _parse_tap_misc_des_7(d.pop("TapMiscDes7", UNSET))

        def _parse_tap_misc_des_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_8 = _parse_tap_misc_des_8(d.pop("TapMiscDes8", UNSET))

        def _parse_tap_misc_des_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_9 = _parse_tap_misc_des_9(d.pop("TapMiscDes9", UNSET))

        def _parse_tap_misc_des_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tap_misc_des_10 = _parse_tap_misc_des_10(d.pop("TapMiscDes10", UNSET))

        count_items = d.pop("CountItems", UNSET)

        _date_tape = d.pop("DateTape", UNSET)
        date_tape: datetime.datetime | Unset
        if isinstance(_date_tape, Unset):
            date_tape = UNSET
        else:
            date_tape = isoparse(_date_tape)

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

        ptsrc = cls(
            id=id,
            des=des,
            tap_misc_des_1=tap_misc_des_1,
            tap_misc_des_2=tap_misc_des_2,
            tap_misc_des_3=tap_misc_des_3,
            tap_misc_des_4=tap_misc_des_4,
            tap_misc_des_5=tap_misc_des_5,
            tap_misc_des_6=tap_misc_des_6,
            tap_misc_des_7=tap_misc_des_7,
            tap_misc_des_8=tap_misc_des_8,
            tap_misc_des_9=tap_misc_des_9,
            tap_misc_des_10=tap_misc_des_10,
            count_items=count_items,
            date_tape=date_tape,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return ptsrc

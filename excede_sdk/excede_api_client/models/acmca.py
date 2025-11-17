from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACMCA")


@_attrs_define
class ACMCA:
    id: None | str | Unset = UNSET
    class_: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    typ: int | Unset = UNSET
    typical_bal: int | Unset = UNSET
    style: int | Unset = UNSET
    schedule: None | str | Unset = UNSET
    tax_category: int | Unset = UNSET
    sensitivity: int | Unset = UNSET
    modify_amt_our_cost: int | Unset = UNSET
    modify_amt_bal_account: int | Unset = UNSET
    inactive: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    profit: None | str | Unset = UNSET
    category: None | str | Unset = UNSET
    sub_category: None | str | Unset = UNSET
    mini_category: None | str | Unset = UNSET
    micro_category: None | str | Unset = UNSET
    mca_id_lnk: None | str | Unset = UNSET
    mca_misc_1: None | str | Unset = UNSET
    mca_misc_2: None | str | Unset = UNSET
    mca_misc_3: None | str | Unset = UNSET
    mca_misc_4: None | str | Unset = UNSET
    mca_misc_5: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        class_: None | str | Unset
        if isinstance(self.class_, Unset):
            class_ = UNSET
        else:
            class_ = self.class_

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        typ = self.typ

        typical_bal = self.typical_bal

        style = self.style

        schedule: None | str | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        else:
            schedule = self.schedule

        tax_category = self.tax_category

        sensitivity = self.sensitivity

        modify_amt_our_cost = self.modify_amt_our_cost

        modify_amt_bal_account = self.modify_amt_bal_account

        inactive = self.inactive

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        profit: None | str | Unset
        if isinstance(self.profit, Unset):
            profit = UNSET
        else:
            profit = self.profit

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        sub_category: None | str | Unset
        if isinstance(self.sub_category, Unset):
            sub_category = UNSET
        else:
            sub_category = self.sub_category

        mini_category: None | str | Unset
        if isinstance(self.mini_category, Unset):
            mini_category = UNSET
        else:
            mini_category = self.mini_category

        micro_category: None | str | Unset
        if isinstance(self.micro_category, Unset):
            micro_category = UNSET
        else:
            micro_category = self.micro_category

        mca_id_lnk: None | str | Unset
        if isinstance(self.mca_id_lnk, Unset):
            mca_id_lnk = UNSET
        else:
            mca_id_lnk = self.mca_id_lnk

        mca_misc_1: None | str | Unset
        if isinstance(self.mca_misc_1, Unset):
            mca_misc_1 = UNSET
        else:
            mca_misc_1 = self.mca_misc_1

        mca_misc_2: None | str | Unset
        if isinstance(self.mca_misc_2, Unset):
            mca_misc_2 = UNSET
        else:
            mca_misc_2 = self.mca_misc_2

        mca_misc_3: None | str | Unset
        if isinstance(self.mca_misc_3, Unset):
            mca_misc_3 = UNSET
        else:
            mca_misc_3 = self.mca_misc_3

        mca_misc_4: None | str | Unset
        if isinstance(self.mca_misc_4, Unset):
            mca_misc_4 = UNSET
        else:
            mca_misc_4 = self.mca_misc_4

        mca_misc_5: None | str | Unset
        if isinstance(self.mca_misc_5, Unset):
            mca_misc_5 = UNSET
        else:
            mca_misc_5 = self.mca_misc_5

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if class_ is not UNSET:
            field_dict["Class"] = class_
        if des is not UNSET:
            field_dict["Des"] = des
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if typical_bal is not UNSET:
            field_dict["TypicalBal"] = typical_bal
        if style is not UNSET:
            field_dict["Style"] = style
        if schedule is not UNSET:
            field_dict["Schedule"] = schedule
        if tax_category is not UNSET:
            field_dict["TaxCategory"] = tax_category
        if sensitivity is not UNSET:
            field_dict["Sensitivity"] = sensitivity
        if modify_amt_our_cost is not UNSET:
            field_dict["ModifyAmtOurCost"] = modify_amt_our_cost
        if modify_amt_bal_account is not UNSET:
            field_dict["ModifyAmtBalAccount"] = modify_amt_bal_account
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if profit is not UNSET:
            field_dict["Profit"] = profit
        if category is not UNSET:
            field_dict["Category"] = category
        if sub_category is not UNSET:
            field_dict["SubCategory"] = sub_category
        if mini_category is not UNSET:
            field_dict["MiniCategory"] = mini_category
        if micro_category is not UNSET:
            field_dict["MicroCategory"] = micro_category
        if mca_id_lnk is not UNSET:
            field_dict["McaIdLnk"] = mca_id_lnk
        if mca_misc_1 is not UNSET:
            field_dict["McaMisc1"] = mca_misc_1
        if mca_misc_2 is not UNSET:
            field_dict["McaMisc2"] = mca_misc_2
        if mca_misc_3 is not UNSET:
            field_dict["McaMisc3"] = mca_misc_3
        if mca_misc_4 is not UNSET:
            field_dict["McaMisc4"] = mca_misc_4
        if mca_misc_5 is not UNSET:
            field_dict["McaMisc5"] = mca_misc_5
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

        def _parse_class_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        class_ = _parse_class_(d.pop("Class", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        typ = d.pop("Typ", UNSET)

        typical_bal = d.pop("TypicalBal", UNSET)

        style = d.pop("Style", UNSET)

        def _parse_schedule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule = _parse_schedule(d.pop("Schedule", UNSET))

        tax_category = d.pop("TaxCategory", UNSET)

        sensitivity = d.pop("Sensitivity", UNSET)

        modify_amt_our_cost = d.pop("ModifyAmtOurCost", UNSET)

        modify_amt_bal_account = d.pop("ModifyAmtBalAccount", UNSET)

        inactive = d.pop("Inactive", UNSET)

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

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_profit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profit = _parse_profit(d.pop("Profit", UNSET))

        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("Category", UNSET))

        def _parse_sub_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sub_category = _parse_sub_category(d.pop("SubCategory", UNSET))

        def _parse_mini_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mini_category = _parse_mini_category(d.pop("MiniCategory", UNSET))

        def _parse_micro_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        micro_category = _parse_micro_category(d.pop("MicroCategory", UNSET))

        def _parse_mca_id_lnk(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_lnk = _parse_mca_id_lnk(d.pop("McaIdLnk", UNSET))

        def _parse_mca_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_1 = _parse_mca_misc_1(d.pop("McaMisc1", UNSET))

        def _parse_mca_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_2 = _parse_mca_misc_2(d.pop("McaMisc2", UNSET))

        def _parse_mca_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_3 = _parse_mca_misc_3(d.pop("McaMisc3", UNSET))

        def _parse_mca_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_4 = _parse_mca_misc_4(d.pop("McaMisc4", UNSET))

        def _parse_mca_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_misc_5 = _parse_mca_misc_5(d.pop("McaMisc5", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acmca = cls(
            id=id,
            class_=class_,
            des=des,
            typ=typ,
            typical_bal=typical_bal,
            style=style,
            schedule=schedule,
            tax_category=tax_category,
            sensitivity=sensitivity,
            modify_amt_our_cost=modify_amt_our_cost,
            modify_amt_bal_account=modify_amt_bal_account,
            inactive=inactive,
            date_create=date_create,
            date_update=date_update,
            brn_id=brn_id,
            profit=profit,
            category=category,
            sub_category=sub_category,
            mini_category=mini_category,
            micro_category=micro_category,
            mca_id_lnk=mca_id_lnk,
            mca_misc_1=mca_misc_1,
            mca_misc_2=mca_misc_2,
            mca_misc_3=mca_misc_3,
            mca_misc_4=mca_misc_4,
            mca_misc_5=mca_misc_5,
            ts=ts,
        )

        return acmca

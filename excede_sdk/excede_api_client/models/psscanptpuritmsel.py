from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSSCANPTPURITMSEL")


@_attrs_define
class PSSCANPTPURITMSEL:
    pur_id: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    status: int | Unset = UNSET
    qty_receive: float | Unset = UNSET
    qty_order: float | Unset = UNSET
    itm_id: int | Unset = UNSET
    src_id: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    acknowledgement: None | str | Unset = UNSET
    bin_id_1: None | str | Unset = UNSET
    bin_id_2: None | str | Unset = UNSET
    amt_cost_receive: float | Unset = UNSET
    special_order: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        pur_id: None | str | Unset
        if isinstance(self.pur_id, Unset):
            pur_id = UNSET
        else:
            pur_id = self.pur_id

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        status = self.status

        qty_receive = self.qty_receive

        qty_order = self.qty_order

        itm_id = self.itm_id

        src_id: None | str | Unset
        if isinstance(self.src_id, Unset):
            src_id = UNSET
        else:
            src_id = self.src_id

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        acknowledgement: None | str | Unset
        if isinstance(self.acknowledgement, Unset):
            acknowledgement = UNSET
        else:
            acknowledgement = self.acknowledgement

        bin_id_1: None | str | Unset
        if isinstance(self.bin_id_1, Unset):
            bin_id_1 = UNSET
        else:
            bin_id_1 = self.bin_id_1

        bin_id_2: None | str | Unset
        if isinstance(self.bin_id_2, Unset):
            bin_id_2 = UNSET
        else:
            bin_id_2 = self.bin_id_2

        amt_cost_receive = self.amt_cost_receive

        special_order: int | None | Unset
        if isinstance(self.special_order, Unset):
            special_order = UNSET
        else:
            special_order = self.special_order

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if pur_id is not UNSET:
            field_dict["PurId"] = pur_id
        if reason is not UNSET:
            field_dict["Reason"] = reason
        if status is not UNSET:
            field_dict["Status"] = status
        if qty_receive is not UNSET:
            field_dict["QtyReceive"] = qty_receive
        if qty_order is not UNSET:
            field_dict["QtyOrder"] = qty_order
        if itm_id is not UNSET:
            field_dict["ItmId"] = itm_id
        if src_id is not UNSET:
            field_dict["SrcId"] = src_id
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if acknowledgement is not UNSET:
            field_dict["Acknowledgement"] = acknowledgement
        if bin_id_1 is not UNSET:
            field_dict["BinId1"] = bin_id_1
        if bin_id_2 is not UNSET:
            field_dict["BinId2"] = bin_id_2
        if amt_cost_receive is not UNSET:
            field_dict["AmtCostReceive"] = amt_cost_receive
        if special_order is not UNSET:
            field_dict["SpecialOrder"] = special_order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_pur_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pur_id = _parse_pur_id(d.pop("PurId", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("Reason", UNSET))

        status = d.pop("Status", UNSET)

        qty_receive = d.pop("QtyReceive", UNSET)

        qty_order = d.pop("QtyOrder", UNSET)

        itm_id = d.pop("ItmId", UNSET)

        def _parse_src_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        src_id = _parse_src_id(d.pop("SrcId", UNSET))

        _date_create = d.pop("DateCreate", UNSET)
        date_create: datetime.datetime | Unset
        if isinstance(_date_create, Unset):
            date_create = UNSET
        else:
            date_create = isoparse(_date_create)

        def _parse_acknowledgement(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acknowledgement = _parse_acknowledgement(d.pop("Acknowledgement", UNSET))

        def _parse_bin_id_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_1 = _parse_bin_id_1(d.pop("BinId1", UNSET))

        def _parse_bin_id_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bin_id_2 = _parse_bin_id_2(d.pop("BinId2", UNSET))

        amt_cost_receive = d.pop("AmtCostReceive", UNSET)

        def _parse_special_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        special_order = _parse_special_order(d.pop("SpecialOrder", UNSET))

        psscanptpuritmsel = cls(
            pur_id=pur_id,
            reason=reason,
            status=status,
            qty_receive=qty_receive,
            qty_order=qty_order,
            itm_id=itm_id,
            src_id=src_id,
            date_create=date_create,
            acknowledgement=acknowledgement,
            bin_id_1=bin_id_1,
            bin_id_2=bin_id_2,
            amt_cost_receive=amt_cost_receive,
            special_order=special_order,
        )

        return psscanptpuritmsel

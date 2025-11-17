from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSAPICOFRMSEL")


@_attrs_define
class PSAPICOFRMSEL:
    frm_id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    frm_typ: int | Unset = UNSET
    rank: int | Unset = UNSET
    typ: None | str | Unset = UNSET
    copies: int | Unset = UNSET
    portable_document_format: int | Unset = UNSET
    printer_name: None | str | Unset = UNSET
    des: None | str | Unset = UNSET
    filename: None | str | Unset = UNSET
    filename_arc: None | str | Unset = UNSET
    params: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET
    order_key: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        frm_id = self.frm_id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        frm_typ = self.frm_typ

        rank = self.rank

        typ: None | str | Unset
        if isinstance(self.typ, Unset):
            typ = UNSET
        else:
            typ = self.typ

        copies = self.copies

        portable_document_format = self.portable_document_format

        printer_name: None | str | Unset
        if isinstance(self.printer_name, Unset):
            printer_name = UNSET
        else:
            printer_name = self.printer_name

        des: None | str | Unset
        if isinstance(self.des, Unset):
            des = UNSET
        else:
            des = self.des

        filename: None | str | Unset
        if isinstance(self.filename, Unset):
            filename = UNSET
        else:
            filename = self.filename

        filename_arc: None | str | Unset
        if isinstance(self.filename_arc, Unset):
            filename_arc = UNSET
        else:
            filename_arc = self.filename_arc

        params: None | str | Unset
        if isinstance(self.params, Unset):
            params = UNSET
        else:
            params = self.params

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        order_key = self.order_key

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if frm_id is not UNSET:
            field_dict["FrmId"] = frm_id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if frm_typ is not UNSET:
            field_dict["FrmTyp"] = frm_typ
        if rank is not UNSET:
            field_dict["Rank"] = rank
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if copies is not UNSET:
            field_dict["Copies"] = copies
        if portable_document_format is not UNSET:
            field_dict["PortableDocumentFormat"] = portable_document_format
        if printer_name is not UNSET:
            field_dict["PrinterName"] = printer_name
        if des is not UNSET:
            field_dict["Des"] = des
        if filename is not UNSET:
            field_dict["Filename"] = filename
        if filename_arc is not UNSET:
            field_dict["FilenameArc"] = filename_arc
        if params is not UNSET:
            field_dict["Params"] = params
        if ts is not UNSET:
            field_dict["TS"] = ts
        if order_key is not UNSET:
            field_dict["OrderKey"] = order_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        frm_id = d.pop("FrmId", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        frm_typ = d.pop("FrmTyp", UNSET)

        rank = d.pop("Rank", UNSET)

        def _parse_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        typ = _parse_typ(d.pop("Typ", UNSET))

        copies = d.pop("Copies", UNSET)

        portable_document_format = d.pop("PortableDocumentFormat", UNSET)

        def _parse_printer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        printer_name = _parse_printer_name(d.pop("PrinterName", UNSET))

        def _parse_des(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        des = _parse_des(d.pop("Des", UNSET))

        def _parse_filename(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filename = _parse_filename(d.pop("Filename", UNSET))

        def _parse_filename_arc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filename_arc = _parse_filename_arc(d.pop("FilenameArc", UNSET))

        def _parse_params(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        params = _parse_params(d.pop("Params", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        order_key = d.pop("OrderKey", UNSET)

        psapicofrmsel = cls(
            frm_id=frm_id,
            brn_id=brn_id,
            frm_typ=frm_typ,
            rank=rank,
            typ=typ,
            copies=copies,
            portable_document_format=portable_document_format,
            printer_name=printer_name,
            des=des,
            filename=filename,
            filename_arc=filename_arc,
            params=params,
            ts=ts,
            order_key=order_key,
        )

        return psapicofrmsel

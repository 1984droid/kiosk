from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACCTL")


@_attrs_define
class ACCTL:
    id: None | str | Unset = UNSET
    mca_id_suspense: None | str | Unset = UNSET
    fl_post_direct: int | Unset = UNSET
    lr_post_direct: int | Unset = UNSET
    pt_post_direct: int | Unset = UNSET
    sv_post_direct: int | Unset = UNSET
    un_post_direct: int | Unset = UNSET
    mem_id_auto: int | Unset = UNSET
    mem_id_prefix: None | str | Unset = UNSET
    mem_id_last: int | Unset = UNSET
    rec_id_auto: int | Unset = UNSET
    rec_id_prefix: None | str | Unset = UNSET
    rec_id_last: int | Unset = UNSET
    dsb_id_auto: int | Unset = UNSET
    dsb_id_prefix: None | str | Unset = UNSET
    dsb_id_last: int | Unset = UNSET
    dep_id_auto: int | Unset = UNSET
    dep_id_prefix: None | str | Unset = UNSET
    dep_id_last: int | Unset = UNSET
    mem_date_create_upd: int | Unset = UNSET
    disable_date_invoice: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        mca_id_suspense: None | str | Unset
        if isinstance(self.mca_id_suspense, Unset):
            mca_id_suspense = UNSET
        else:
            mca_id_suspense = self.mca_id_suspense

        fl_post_direct = self.fl_post_direct

        lr_post_direct = self.lr_post_direct

        pt_post_direct = self.pt_post_direct

        sv_post_direct = self.sv_post_direct

        un_post_direct = self.un_post_direct

        mem_id_auto = self.mem_id_auto

        mem_id_prefix: None | str | Unset
        if isinstance(self.mem_id_prefix, Unset):
            mem_id_prefix = UNSET
        else:
            mem_id_prefix = self.mem_id_prefix

        mem_id_last = self.mem_id_last

        rec_id_auto = self.rec_id_auto

        rec_id_prefix: None | str | Unset
        if isinstance(self.rec_id_prefix, Unset):
            rec_id_prefix = UNSET
        else:
            rec_id_prefix = self.rec_id_prefix

        rec_id_last = self.rec_id_last

        dsb_id_auto = self.dsb_id_auto

        dsb_id_prefix: None | str | Unset
        if isinstance(self.dsb_id_prefix, Unset):
            dsb_id_prefix = UNSET
        else:
            dsb_id_prefix = self.dsb_id_prefix

        dsb_id_last = self.dsb_id_last

        dep_id_auto = self.dep_id_auto

        dep_id_prefix: None | str | Unset
        if isinstance(self.dep_id_prefix, Unset):
            dep_id_prefix = UNSET
        else:
            dep_id_prefix = self.dep_id_prefix

        dep_id_last = self.dep_id_last

        mem_date_create_upd = self.mem_date_create_upd

        disable_date_invoice = self.disable_date_invoice

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if mca_id_suspense is not UNSET:
            field_dict["McaIdSuspense"] = mca_id_suspense
        if fl_post_direct is not UNSET:
            field_dict["FlPostDirect"] = fl_post_direct
        if lr_post_direct is not UNSET:
            field_dict["LrPostDirect"] = lr_post_direct
        if pt_post_direct is not UNSET:
            field_dict["PtPostDirect"] = pt_post_direct
        if sv_post_direct is not UNSET:
            field_dict["SvPostDirect"] = sv_post_direct
        if un_post_direct is not UNSET:
            field_dict["UnPostDirect"] = un_post_direct
        if mem_id_auto is not UNSET:
            field_dict["MemIdAuto"] = mem_id_auto
        if mem_id_prefix is not UNSET:
            field_dict["MemIdPrefix"] = mem_id_prefix
        if mem_id_last is not UNSET:
            field_dict["MemIdLast"] = mem_id_last
        if rec_id_auto is not UNSET:
            field_dict["RecIdAuto"] = rec_id_auto
        if rec_id_prefix is not UNSET:
            field_dict["RecIdPrefix"] = rec_id_prefix
        if rec_id_last is not UNSET:
            field_dict["RecIdLast"] = rec_id_last
        if dsb_id_auto is not UNSET:
            field_dict["DsbIdAuto"] = dsb_id_auto
        if dsb_id_prefix is not UNSET:
            field_dict["DsbIdPrefix"] = dsb_id_prefix
        if dsb_id_last is not UNSET:
            field_dict["DsbIdLast"] = dsb_id_last
        if dep_id_auto is not UNSET:
            field_dict["DepIdAuto"] = dep_id_auto
        if dep_id_prefix is not UNSET:
            field_dict["DepIdPrefix"] = dep_id_prefix
        if dep_id_last is not UNSET:
            field_dict["DepIdLast"] = dep_id_last
        if mem_date_create_upd is not UNSET:
            field_dict["MemDateCreateUpd"] = mem_date_create_upd
        if disable_date_invoice is not UNSET:
            field_dict["DisableDateInvoice"] = disable_date_invoice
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

        def _parse_mca_id_suspense(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id_suspense = _parse_mca_id_suspense(d.pop("McaIdSuspense", UNSET))

        fl_post_direct = d.pop("FlPostDirect", UNSET)

        lr_post_direct = d.pop("LrPostDirect", UNSET)

        pt_post_direct = d.pop("PtPostDirect", UNSET)

        sv_post_direct = d.pop("SvPostDirect", UNSET)

        un_post_direct = d.pop("UnPostDirect", UNSET)

        mem_id_auto = d.pop("MemIdAuto", UNSET)

        def _parse_mem_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mem_id_prefix = _parse_mem_id_prefix(d.pop("MemIdPrefix", UNSET))

        mem_id_last = d.pop("MemIdLast", UNSET)

        rec_id_auto = d.pop("RecIdAuto", UNSET)

        def _parse_rec_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rec_id_prefix = _parse_rec_id_prefix(d.pop("RecIdPrefix", UNSET))

        rec_id_last = d.pop("RecIdLast", UNSET)

        dsb_id_auto = d.pop("DsbIdAuto", UNSET)

        def _parse_dsb_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dsb_id_prefix = _parse_dsb_id_prefix(d.pop("DsbIdPrefix", UNSET))

        dsb_id_last = d.pop("DsbIdLast", UNSET)

        dep_id_auto = d.pop("DepIdAuto", UNSET)

        def _parse_dep_id_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dep_id_prefix = _parse_dep_id_prefix(d.pop("DepIdPrefix", UNSET))

        dep_id_last = d.pop("DepIdLast", UNSET)

        mem_date_create_upd = d.pop("MemDateCreateUpd", UNSET)

        disable_date_invoice = d.pop("DisableDateInvoice", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acctl = cls(
            id=id,
            mca_id_suspense=mca_id_suspense,
            fl_post_direct=fl_post_direct,
            lr_post_direct=lr_post_direct,
            pt_post_direct=pt_post_direct,
            sv_post_direct=sv_post_direct,
            un_post_direct=un_post_direct,
            mem_id_auto=mem_id_auto,
            mem_id_prefix=mem_id_prefix,
            mem_id_last=mem_id_last,
            rec_id_auto=rec_id_auto,
            rec_id_prefix=rec_id_prefix,
            rec_id_last=rec_id_last,
            dsb_id_auto=dsb_id_auto,
            dsb_id_prefix=dsb_id_prefix,
            dsb_id_last=dsb_id_last,
            dep_id_auto=dep_id_auto,
            dep_id_prefix=dep_id_prefix,
            dep_id_last=dep_id_last,
            mem_date_create_upd=mem_date_create_upd,
            disable_date_invoice=disable_date_invoice,
            ts=ts,
        )

        return acctl

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COWSPITM")


@_attrs_define
class COWSPITM:
    id: int | Unset = UNSET
    wsp_id: int | Unset = UNSET
    master_itm_id: int | None | Unset = UNSET
    master_sort: int | Unset = UNSET
    user_sort: int | Unset = UNSET
    depth: int | Unset = UNSET
    permissions: int | Unset = UNSET
    typ: int | Unset = UNSET
    name: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        wsp_id = self.wsp_id

        master_itm_id: int | None | Unset
        if isinstance(self.master_itm_id, Unset):
            master_itm_id = UNSET
        else:
            master_itm_id = self.master_itm_id

        master_sort = self.master_sort

        user_sort = self.user_sort

        depth = self.depth

        permissions = self.permissions

        typ = self.typ

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if wsp_id is not UNSET:
            field_dict["WspId"] = wsp_id
        if master_itm_id is not UNSET:
            field_dict["MasterItmId"] = master_itm_id
        if master_sort is not UNSET:
            field_dict["MasterSort"] = master_sort
        if user_sort is not UNSET:
            field_dict["UserSort"] = user_sort
        if depth is not UNSET:
            field_dict["Depth"] = depth
        if permissions is not UNSET:
            field_dict["Permissions"] = permissions
        if typ is not UNSET:
            field_dict["Typ"] = typ
        if name is not UNSET:
            field_dict["Name"] = name
        if url is not UNSET:
            field_dict["Url"] = url
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        wsp_id = d.pop("WspId", UNSET)

        def _parse_master_itm_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        master_itm_id = _parse_master_itm_id(d.pop("MasterItmId", UNSET))

        master_sort = d.pop("MasterSort", UNSET)

        user_sort = d.pop("UserSort", UNSET)

        depth = d.pop("Depth", UNSET)

        permissions = d.pop("Permissions", UNSET)

        typ = d.pop("Typ", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("Url", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cowspitm = cls(
            id=id,
            wsp_id=wsp_id,
            master_itm_id=master_itm_id,
            master_sort=master_sort,
            user_sort=user_sort,
            depth=depth,
            permissions=permissions,
            typ=typ,
            name=name,
            url=url,
            ts=ts,
        )

        return cowspitm

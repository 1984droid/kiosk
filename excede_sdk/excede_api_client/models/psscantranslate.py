from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PSSCANTRANSLATE")


@_attrs_define
class PSSCANTRANSLATE:
    id: int | Unset = UNSET
    brn_id: None | str | Unset = UNSET
    ven_prt_id_scan: None | str | Unset = UNSET
    ven_prt_id_mapped: None | str | Unset = UNSET
    date_access: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        brn_id: None | str | Unset
        if isinstance(self.brn_id, Unset):
            brn_id = UNSET
        else:
            brn_id = self.brn_id

        ven_prt_id_scan: None | str | Unset
        if isinstance(self.ven_prt_id_scan, Unset):
            ven_prt_id_scan = UNSET
        else:
            ven_prt_id_scan = self.ven_prt_id_scan

        ven_prt_id_mapped: None | str | Unset
        if isinstance(self.ven_prt_id_mapped, Unset):
            ven_prt_id_mapped = UNSET
        else:
            ven_prt_id_mapped = self.ven_prt_id_mapped

        date_access: None | str | Unset
        if isinstance(self.date_access, Unset):
            date_access = UNSET
        elif isinstance(self.date_access, datetime.datetime):
            date_access = self.date_access.isoformat()
        else:
            date_access = self.date_access

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if brn_id is not UNSET:
            field_dict["BrnId"] = brn_id
        if ven_prt_id_scan is not UNSET:
            field_dict["VenPrtIdScan"] = ven_prt_id_scan
        if ven_prt_id_mapped is not UNSET:
            field_dict["VenPrtIdMapped"] = ven_prt_id_mapped
        if date_access is not UNSET:
            field_dict["DateAccess"] = date_access

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_brn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_id = _parse_brn_id(d.pop("BrnId", UNSET))

        def _parse_ven_prt_id_scan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id_scan = _parse_ven_prt_id_scan(d.pop("VenPrtIdScan", UNSET))

        def _parse_ven_prt_id_mapped(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ven_prt_id_mapped = _parse_ven_prt_id_mapped(d.pop("VenPrtIdMapped", UNSET))

        def _parse_date_access(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_access_type_0 = isoparse(data)

                return date_access_type_0
            except:  # noqa: E722
                pass
            return cast(datetime.datetime | None | Unset, data)

        date_access = _parse_date_access(d.pop("DateAccess", UNSET))

        psscantranslate = cls(
            id=id,
            brn_id=brn_id,
            ven_prt_id_scan=ven_prt_id_scan,
            ven_prt_id_mapped=ven_prt_id_mapped,
            date_access=date_access,
        )

        return psscantranslate

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SVDSPWFL")


@_attrs_define
class SVDSPWFL:
    id: int | Unset = UNSET
    sls_id: None | str | Unset = UNSET
    ops_id: int | None | Unset = UNSET
    object_type: int | Unset = UNSET
    rank: int | None | Unset = UNSET
    step: None | str | Unset = UNSET
    team: None | str | Unset = UNSET
    related_itm_id: int | None | Unset = UNSET
    cus_drv_id: None | str | Unset = UNSET
    cus_con_id: int | None | Unset = UNSET
    wrk_addr_1: None | str | Unset = UNSET
    wrk_addr_2: None | str | Unset = UNSET
    wrk_city: None | str | Unset = UNSET
    wrk_county: None | str | Unset = UNSET
    wrk_state: None | str | Unset = UNSET
    wrk_post: None | str | Unset = UNSET
    wrk_latitude: float | None | Unset = UNSET
    wrk_longitude: float | None | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sls_id: None | str | Unset
        if isinstance(self.sls_id, Unset):
            sls_id = UNSET
        else:
            sls_id = self.sls_id

        ops_id: int | None | Unset
        if isinstance(self.ops_id, Unset):
            ops_id = UNSET
        else:
            ops_id = self.ops_id

        object_type = self.object_type

        rank: int | None | Unset
        if isinstance(self.rank, Unset):
            rank = UNSET
        else:
            rank = self.rank

        step: None | str | Unset
        if isinstance(self.step, Unset):
            step = UNSET
        else:
            step = self.step

        team: None | str | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        related_itm_id: int | None | Unset
        if isinstance(self.related_itm_id, Unset):
            related_itm_id = UNSET
        else:
            related_itm_id = self.related_itm_id

        cus_drv_id: None | str | Unset
        if isinstance(self.cus_drv_id, Unset):
            cus_drv_id = UNSET
        else:
            cus_drv_id = self.cus_drv_id

        cus_con_id: int | None | Unset
        if isinstance(self.cus_con_id, Unset):
            cus_con_id = UNSET
        else:
            cus_con_id = self.cus_con_id

        wrk_addr_1: None | str | Unset
        if isinstance(self.wrk_addr_1, Unset):
            wrk_addr_1 = UNSET
        else:
            wrk_addr_1 = self.wrk_addr_1

        wrk_addr_2: None | str | Unset
        if isinstance(self.wrk_addr_2, Unset):
            wrk_addr_2 = UNSET
        else:
            wrk_addr_2 = self.wrk_addr_2

        wrk_city: None | str | Unset
        if isinstance(self.wrk_city, Unset):
            wrk_city = UNSET
        else:
            wrk_city = self.wrk_city

        wrk_county: None | str | Unset
        if isinstance(self.wrk_county, Unset):
            wrk_county = UNSET
        else:
            wrk_county = self.wrk_county

        wrk_state: None | str | Unset
        if isinstance(self.wrk_state, Unset):
            wrk_state = UNSET
        else:
            wrk_state = self.wrk_state

        wrk_post: None | str | Unset
        if isinstance(self.wrk_post, Unset):
            wrk_post = UNSET
        else:
            wrk_post = self.wrk_post

        wrk_latitude: float | None | Unset
        if isinstance(self.wrk_latitude, Unset):
            wrk_latitude = UNSET
        else:
            wrk_latitude = self.wrk_latitude

        wrk_longitude: float | None | Unset
        if isinstance(self.wrk_longitude, Unset):
            wrk_longitude = UNSET
        else:
            wrk_longitude = self.wrk_longitude

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if sls_id is not UNSET:
            field_dict["SlsId"] = sls_id
        if ops_id is not UNSET:
            field_dict["OpsId"] = ops_id
        if object_type is not UNSET:
            field_dict["ObjectType"] = object_type
        if rank is not UNSET:
            field_dict["Rank"] = rank
        if step is not UNSET:
            field_dict["Step"] = step
        if team is not UNSET:
            field_dict["Team"] = team
        if related_itm_id is not UNSET:
            field_dict["RelatedItmId"] = related_itm_id
        if cus_drv_id is not UNSET:
            field_dict["CusDrvId"] = cus_drv_id
        if cus_con_id is not UNSET:
            field_dict["CusConId"] = cus_con_id
        if wrk_addr_1 is not UNSET:
            field_dict["WrkAddr1"] = wrk_addr_1
        if wrk_addr_2 is not UNSET:
            field_dict["WrkAddr2"] = wrk_addr_2
        if wrk_city is not UNSET:
            field_dict["WrkCity"] = wrk_city
        if wrk_county is not UNSET:
            field_dict["WrkCounty"] = wrk_county
        if wrk_state is not UNSET:
            field_dict["WrkState"] = wrk_state
        if wrk_post is not UNSET:
            field_dict["WrkPost"] = wrk_post
        if wrk_latitude is not UNSET:
            field_dict["WrkLatitude"] = wrk_latitude
        if wrk_longitude is not UNSET:
            field_dict["WrkLongitude"] = wrk_longitude
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_sls_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sls_id = _parse_sls_id(d.pop("SlsId", UNSET))

        def _parse_ops_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ops_id = _parse_ops_id(d.pop("OpsId", UNSET))

        object_type = d.pop("ObjectType", UNSET)

        def _parse_rank(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rank = _parse_rank(d.pop("Rank", UNSET))

        def _parse_step(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        step = _parse_step(d.pop("Step", UNSET))

        def _parse_team(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team = _parse_team(d.pop("Team", UNSET))

        def _parse_related_itm_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        related_itm_id = _parse_related_itm_id(d.pop("RelatedItmId", UNSET))

        def _parse_cus_drv_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_drv_id = _parse_cus_drv_id(d.pop("CusDrvId", UNSET))

        def _parse_cus_con_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cus_con_id = _parse_cus_con_id(d.pop("CusConId", UNSET))

        def _parse_wrk_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wrk_addr_1 = _parse_wrk_addr_1(d.pop("WrkAddr1", UNSET))

        def _parse_wrk_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wrk_addr_2 = _parse_wrk_addr_2(d.pop("WrkAddr2", UNSET))

        def _parse_wrk_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wrk_city = _parse_wrk_city(d.pop("WrkCity", UNSET))

        def _parse_wrk_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wrk_county = _parse_wrk_county(d.pop("WrkCounty", UNSET))

        def _parse_wrk_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wrk_state = _parse_wrk_state(d.pop("WrkState", UNSET))

        def _parse_wrk_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wrk_post = _parse_wrk_post(d.pop("WrkPost", UNSET))

        def _parse_wrk_latitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        wrk_latitude = _parse_wrk_latitude(d.pop("WrkLatitude", UNSET))

        def _parse_wrk_longitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        wrk_longitude = _parse_wrk_longitude(d.pop("WrkLongitude", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        svdspwfl = cls(
            id=id,
            sls_id=sls_id,
            ops_id=ops_id,
            object_type=object_type,
            rank=rank,
            step=step,
            team=team,
            related_itm_id=related_itm_id,
            cus_drv_id=cus_drv_id,
            cus_con_id=cus_con_id,
            wrk_addr_1=wrk_addr_1,
            wrk_addr_2=wrk_addr_2,
            wrk_city=wrk_city,
            wrk_county=wrk_county,
            wrk_state=wrk_state,
            wrk_post=wrk_post,
            wrk_latitude=wrk_latitude,
            wrk_longitude=wrk_longitude,
            ts=ts,
        )

        return svdspwfl

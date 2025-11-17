from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ACBNK")


@_attrs_define
class ACBNK:
    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    acct_nbr: None | str | Unset = UNSET
    route_nbr: None | str | Unset = UNSET
    addr_1: None | str | Unset = UNSET
    addr_2: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    post: None | str | Unset = UNSET
    phone_1: None | str | Unset = UNSET
    phone_2: None | str | Unset = UNSET
    fax: None | str | Unset = UNSET
    contact: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    dep_typ_id: None | str | Unset = UNSET
    mem_typ_id: None | str | Unset = UNSET
    check_auto: int | Unset = UNSET
    check_prefix: None | str | Unset = UNSET
    check_last: int | Unset = UNSET
    count_items_per_stub: int | Unset = UNSET
    check_form_rank: int | Unset = UNSET
    cur_exch: int | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        acct_nbr: None | str | Unset
        if isinstance(self.acct_nbr, Unset):
            acct_nbr = UNSET
        else:
            acct_nbr = self.acct_nbr

        route_nbr: None | str | Unset
        if isinstance(self.route_nbr, Unset):
            route_nbr = UNSET
        else:
            route_nbr = self.route_nbr

        addr_1: None | str | Unset
        if isinstance(self.addr_1, Unset):
            addr_1 = UNSET
        else:
            addr_1 = self.addr_1

        addr_2: None | str | Unset
        if isinstance(self.addr_2, Unset):
            addr_2 = UNSET
        else:
            addr_2 = self.addr_2

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        post: None | str | Unset
        if isinstance(self.post, Unset):
            post = UNSET
        else:
            post = self.post

        phone_1: None | str | Unset
        if isinstance(self.phone_1, Unset):
            phone_1 = UNSET
        else:
            phone_1 = self.phone_1

        phone_2: None | str | Unset
        if isinstance(self.phone_2, Unset):
            phone_2 = UNSET
        else:
            phone_2 = self.phone_2

        fax: None | str | Unset
        if isinstance(self.fax, Unset):
            fax = UNSET
        else:
            fax = self.fax

        contact: None | str | Unset
        if isinstance(self.contact, Unset):
            contact = UNSET
        else:
            contact = self.contact

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        dep_typ_id: None | str | Unset
        if isinstance(self.dep_typ_id, Unset):
            dep_typ_id = UNSET
        else:
            dep_typ_id = self.dep_typ_id

        mem_typ_id: None | str | Unset
        if isinstance(self.mem_typ_id, Unset):
            mem_typ_id = UNSET
        else:
            mem_typ_id = self.mem_typ_id

        check_auto = self.check_auto

        check_prefix: None | str | Unset
        if isinstance(self.check_prefix, Unset):
            check_prefix = UNSET
        else:
            check_prefix = self.check_prefix

        check_last = self.check_last

        count_items_per_stub = self.count_items_per_stub

        check_form_rank = self.check_form_rank

        cur_exch = self.cur_exch

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if name is not UNSET:
            field_dict["Name"] = name
        if acct_nbr is not UNSET:
            field_dict["AcctNbr"] = acct_nbr
        if route_nbr is not UNSET:
            field_dict["RouteNbr"] = route_nbr
        if addr_1 is not UNSET:
            field_dict["Addr1"] = addr_1
        if addr_2 is not UNSET:
            field_dict["Addr2"] = addr_2
        if city is not UNSET:
            field_dict["City"] = city
        if state is not UNSET:
            field_dict["State"] = state
        if post is not UNSET:
            field_dict["Post"] = post
        if phone_1 is not UNSET:
            field_dict["Phone1"] = phone_1
        if phone_2 is not UNSET:
            field_dict["Phone2"] = phone_2
        if fax is not UNSET:
            field_dict["Fax"] = fax
        if contact is not UNSET:
            field_dict["Contact"] = contact
        if email is not UNSET:
            field_dict["Email"] = email
        if dep_typ_id is not UNSET:
            field_dict["DepTypId"] = dep_typ_id
        if mem_typ_id is not UNSET:
            field_dict["MemTypId"] = mem_typ_id
        if check_auto is not UNSET:
            field_dict["CheckAuto"] = check_auto
        if check_prefix is not UNSET:
            field_dict["CheckPrefix"] = check_prefix
        if check_last is not UNSET:
            field_dict["CheckLast"] = check_last
        if count_items_per_stub is not UNSET:
            field_dict["CountItemsPerStub"] = count_items_per_stub
        if check_form_rank is not UNSET:
            field_dict["CheckFormRank"] = check_form_rank
        if cur_exch is not UNSET:
            field_dict["CurExch"] = cur_exch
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

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("Name", UNSET))

        def _parse_acct_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acct_nbr = _parse_acct_nbr(d.pop("AcctNbr", UNSET))

        def _parse_route_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_nbr = _parse_route_nbr(d.pop("RouteNbr", UNSET))

        def _parse_addr_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        addr_1 = _parse_addr_1(d.pop("Addr1", UNSET))

        def _parse_addr_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        addr_2 = _parse_addr_2(d.pop("Addr2", UNSET))

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("City", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("State", UNSET))

        def _parse_post(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        post = _parse_post(d.pop("Post", UNSET))

        def _parse_phone_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_1 = _parse_phone_1(d.pop("Phone1", UNSET))

        def _parse_phone_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_2 = _parse_phone_2(d.pop("Phone2", UNSET))

        def _parse_fax(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fax = _parse_fax(d.pop("Fax", UNSET))

        def _parse_contact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact = _parse_contact(d.pop("Contact", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("Email", UNSET))

        def _parse_dep_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dep_typ_id = _parse_dep_typ_id(d.pop("DepTypId", UNSET))

        def _parse_mem_typ_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mem_typ_id = _parse_mem_typ_id(d.pop("MemTypId", UNSET))

        check_auto = d.pop("CheckAuto", UNSET)

        def _parse_check_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_prefix = _parse_check_prefix(d.pop("CheckPrefix", UNSET))

        check_last = d.pop("CheckLast", UNSET)

        count_items_per_stub = d.pop("CountItemsPerStub", UNSET)

        check_form_rank = d.pop("CheckFormRank", UNSET)

        cur_exch = d.pop("CurExch", UNSET)

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        acbnk = cls(
            id=id,
            name=name,
            acct_nbr=acct_nbr,
            route_nbr=route_nbr,
            addr_1=addr_1,
            addr_2=addr_2,
            city=city,
            state=state,
            post=post,
            phone_1=phone_1,
            phone_2=phone_2,
            fax=fax,
            contact=contact,
            email=email,
            dep_typ_id=dep_typ_id,
            mem_typ_id=mem_typ_id,
            check_auto=check_auto,
            check_prefix=check_prefix,
            check_last=check_last,
            count_items_per_stub=count_items_per_stub,
            check_form_rank=check_form_rank,
            cur_exch=cur_exch,
            ts=ts,
        )

        return acbnk

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCORP")


@_attrs_define
class COCORP:
    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    addr_1: None | str | Unset = UNSET
    addr_2: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    county: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    post: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    phone_1: None | str | Unset = UNSET
    phone_2: None | str | Unset = UNSET
    fax: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    corp_misc_1: None | str | Unset = UNSET
    corp_misc_2: None | str | Unset = UNSET
    corp_misc_3: None | str | Unset = UNSET
    corp_misc_4: None | str | Unset = UNSET
    corp_misc_5: None | str | Unset = UNSET
    corp_misc_6: None | str | Unset = UNSET
    corp_misc_7: None | str | Unset = UNSET
    corp_misc_8: None | str | Unset = UNSET
    corp_misc_9: None | str | Unset = UNSET
    corp_misc_10: None | str | Unset = UNSET
    corp_misc_11: None | str | Unset = UNSET
    corp_misc_12: None | str | Unset = UNSET
    corp_misc_13: None | str | Unset = UNSET
    corp_misc_14: None | str | Unset = UNSET
    corp_misc_15: None | str | Unset = UNSET
    corp_misc_16: None | str | Unset = UNSET
    corp_misc_17: None | str | Unset = UNSET
    corp_misc_18: None | str | Unset = UNSET
    corp_misc_19: None | str | Unset = UNSET
    corp_misc_20: None | str | Unset = UNSET
    fed_tax_id_nbr: None | str | Unset = UNSET
    st_tax_id_nbr: None | str | Unset = UNSET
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

        county: None | str | Unset
        if isinstance(self.county, Unset):
            county = UNSET
        else:
            county = self.county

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

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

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

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        corp_misc_1: None | str | Unset
        if isinstance(self.corp_misc_1, Unset):
            corp_misc_1 = UNSET
        else:
            corp_misc_1 = self.corp_misc_1

        corp_misc_2: None | str | Unset
        if isinstance(self.corp_misc_2, Unset):
            corp_misc_2 = UNSET
        else:
            corp_misc_2 = self.corp_misc_2

        corp_misc_3: None | str | Unset
        if isinstance(self.corp_misc_3, Unset):
            corp_misc_3 = UNSET
        else:
            corp_misc_3 = self.corp_misc_3

        corp_misc_4: None | str | Unset
        if isinstance(self.corp_misc_4, Unset):
            corp_misc_4 = UNSET
        else:
            corp_misc_4 = self.corp_misc_4

        corp_misc_5: None | str | Unset
        if isinstance(self.corp_misc_5, Unset):
            corp_misc_5 = UNSET
        else:
            corp_misc_5 = self.corp_misc_5

        corp_misc_6: None | str | Unset
        if isinstance(self.corp_misc_6, Unset):
            corp_misc_6 = UNSET
        else:
            corp_misc_6 = self.corp_misc_6

        corp_misc_7: None | str | Unset
        if isinstance(self.corp_misc_7, Unset):
            corp_misc_7 = UNSET
        else:
            corp_misc_7 = self.corp_misc_7

        corp_misc_8: None | str | Unset
        if isinstance(self.corp_misc_8, Unset):
            corp_misc_8 = UNSET
        else:
            corp_misc_8 = self.corp_misc_8

        corp_misc_9: None | str | Unset
        if isinstance(self.corp_misc_9, Unset):
            corp_misc_9 = UNSET
        else:
            corp_misc_9 = self.corp_misc_9

        corp_misc_10: None | str | Unset
        if isinstance(self.corp_misc_10, Unset):
            corp_misc_10 = UNSET
        else:
            corp_misc_10 = self.corp_misc_10

        corp_misc_11: None | str | Unset
        if isinstance(self.corp_misc_11, Unset):
            corp_misc_11 = UNSET
        else:
            corp_misc_11 = self.corp_misc_11

        corp_misc_12: None | str | Unset
        if isinstance(self.corp_misc_12, Unset):
            corp_misc_12 = UNSET
        else:
            corp_misc_12 = self.corp_misc_12

        corp_misc_13: None | str | Unset
        if isinstance(self.corp_misc_13, Unset):
            corp_misc_13 = UNSET
        else:
            corp_misc_13 = self.corp_misc_13

        corp_misc_14: None | str | Unset
        if isinstance(self.corp_misc_14, Unset):
            corp_misc_14 = UNSET
        else:
            corp_misc_14 = self.corp_misc_14

        corp_misc_15: None | str | Unset
        if isinstance(self.corp_misc_15, Unset):
            corp_misc_15 = UNSET
        else:
            corp_misc_15 = self.corp_misc_15

        corp_misc_16: None | str | Unset
        if isinstance(self.corp_misc_16, Unset):
            corp_misc_16 = UNSET
        else:
            corp_misc_16 = self.corp_misc_16

        corp_misc_17: None | str | Unset
        if isinstance(self.corp_misc_17, Unset):
            corp_misc_17 = UNSET
        else:
            corp_misc_17 = self.corp_misc_17

        corp_misc_18: None | str | Unset
        if isinstance(self.corp_misc_18, Unset):
            corp_misc_18 = UNSET
        else:
            corp_misc_18 = self.corp_misc_18

        corp_misc_19: None | str | Unset
        if isinstance(self.corp_misc_19, Unset):
            corp_misc_19 = UNSET
        else:
            corp_misc_19 = self.corp_misc_19

        corp_misc_20: None | str | Unset
        if isinstance(self.corp_misc_20, Unset):
            corp_misc_20 = UNSET
        else:
            corp_misc_20 = self.corp_misc_20

        fed_tax_id_nbr: None | str | Unset
        if isinstance(self.fed_tax_id_nbr, Unset):
            fed_tax_id_nbr = UNSET
        else:
            fed_tax_id_nbr = self.fed_tax_id_nbr

        st_tax_id_nbr: None | str | Unset
        if isinstance(self.st_tax_id_nbr, Unset):
            st_tax_id_nbr = UNSET
        else:
            st_tax_id_nbr = self.st_tax_id_nbr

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
        if addr_1 is not UNSET:
            field_dict["Addr1"] = addr_1
        if addr_2 is not UNSET:
            field_dict["Addr2"] = addr_2
        if city is not UNSET:
            field_dict["City"] = city
        if county is not UNSET:
            field_dict["County"] = county
        if state is not UNSET:
            field_dict["State"] = state
        if post is not UNSET:
            field_dict["Post"] = post
        if country is not UNSET:
            field_dict["Country"] = country
        if phone_1 is not UNSET:
            field_dict["Phone1"] = phone_1
        if phone_2 is not UNSET:
            field_dict["Phone2"] = phone_2
        if fax is not UNSET:
            field_dict["Fax"] = fax
        if email is not UNSET:
            field_dict["Email"] = email
        if corp_misc_1 is not UNSET:
            field_dict["CorpMisc1"] = corp_misc_1
        if corp_misc_2 is not UNSET:
            field_dict["CorpMisc2"] = corp_misc_2
        if corp_misc_3 is not UNSET:
            field_dict["CorpMisc3"] = corp_misc_3
        if corp_misc_4 is not UNSET:
            field_dict["CorpMisc4"] = corp_misc_4
        if corp_misc_5 is not UNSET:
            field_dict["CorpMisc5"] = corp_misc_5
        if corp_misc_6 is not UNSET:
            field_dict["CorpMisc6"] = corp_misc_6
        if corp_misc_7 is not UNSET:
            field_dict["CorpMisc7"] = corp_misc_7
        if corp_misc_8 is not UNSET:
            field_dict["CorpMisc8"] = corp_misc_8
        if corp_misc_9 is not UNSET:
            field_dict["CorpMisc9"] = corp_misc_9
        if corp_misc_10 is not UNSET:
            field_dict["CorpMisc10"] = corp_misc_10
        if corp_misc_11 is not UNSET:
            field_dict["CorpMisc11"] = corp_misc_11
        if corp_misc_12 is not UNSET:
            field_dict["CorpMisc12"] = corp_misc_12
        if corp_misc_13 is not UNSET:
            field_dict["CorpMisc13"] = corp_misc_13
        if corp_misc_14 is not UNSET:
            field_dict["CorpMisc14"] = corp_misc_14
        if corp_misc_15 is not UNSET:
            field_dict["CorpMisc15"] = corp_misc_15
        if corp_misc_16 is not UNSET:
            field_dict["CorpMisc16"] = corp_misc_16
        if corp_misc_17 is not UNSET:
            field_dict["CorpMisc17"] = corp_misc_17
        if corp_misc_18 is not UNSET:
            field_dict["CorpMisc18"] = corp_misc_18
        if corp_misc_19 is not UNSET:
            field_dict["CorpMisc19"] = corp_misc_19
        if corp_misc_20 is not UNSET:
            field_dict["CorpMisc20"] = corp_misc_20
        if fed_tax_id_nbr is not UNSET:
            field_dict["FedTaxIdNbr"] = fed_tax_id_nbr
        if st_tax_id_nbr is not UNSET:
            field_dict["StTaxIdNbr"] = st_tax_id_nbr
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

        def _parse_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        county = _parse_county(d.pop("County", UNSET))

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

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("Country", UNSET))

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

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("Email", UNSET))

        def _parse_corp_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_1 = _parse_corp_misc_1(d.pop("CorpMisc1", UNSET))

        def _parse_corp_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_2 = _parse_corp_misc_2(d.pop("CorpMisc2", UNSET))

        def _parse_corp_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_3 = _parse_corp_misc_3(d.pop("CorpMisc3", UNSET))

        def _parse_corp_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_4 = _parse_corp_misc_4(d.pop("CorpMisc4", UNSET))

        def _parse_corp_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_5 = _parse_corp_misc_5(d.pop("CorpMisc5", UNSET))

        def _parse_corp_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_6 = _parse_corp_misc_6(d.pop("CorpMisc6", UNSET))

        def _parse_corp_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_7 = _parse_corp_misc_7(d.pop("CorpMisc7", UNSET))

        def _parse_corp_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_8 = _parse_corp_misc_8(d.pop("CorpMisc8", UNSET))

        def _parse_corp_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_9 = _parse_corp_misc_9(d.pop("CorpMisc9", UNSET))

        def _parse_corp_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_10 = _parse_corp_misc_10(d.pop("CorpMisc10", UNSET))

        def _parse_corp_misc_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_11 = _parse_corp_misc_11(d.pop("CorpMisc11", UNSET))

        def _parse_corp_misc_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_12 = _parse_corp_misc_12(d.pop("CorpMisc12", UNSET))

        def _parse_corp_misc_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_13 = _parse_corp_misc_13(d.pop("CorpMisc13", UNSET))

        def _parse_corp_misc_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_14 = _parse_corp_misc_14(d.pop("CorpMisc14", UNSET))

        def _parse_corp_misc_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_15 = _parse_corp_misc_15(d.pop("CorpMisc15", UNSET))

        def _parse_corp_misc_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_16 = _parse_corp_misc_16(d.pop("CorpMisc16", UNSET))

        def _parse_corp_misc_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_17 = _parse_corp_misc_17(d.pop("CorpMisc17", UNSET))

        def _parse_corp_misc_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_18 = _parse_corp_misc_18(d.pop("CorpMisc18", UNSET))

        def _parse_corp_misc_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_19 = _parse_corp_misc_19(d.pop("CorpMisc19", UNSET))

        def _parse_corp_misc_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        corp_misc_20 = _parse_corp_misc_20(d.pop("CorpMisc20", UNSET))

        def _parse_fed_tax_id_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fed_tax_id_nbr = _parse_fed_tax_id_nbr(d.pop("FedTaxIdNbr", UNSET))

        def _parse_st_tax_id_nbr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        st_tax_id_nbr = _parse_st_tax_id_nbr(d.pop("StTaxIdNbr", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cocorp = cls(
            id=id,
            name=name,
            addr_1=addr_1,
            addr_2=addr_2,
            city=city,
            county=county,
            state=state,
            post=post,
            country=country,
            phone_1=phone_1,
            phone_2=phone_2,
            fax=fax,
            email=email,
            corp_misc_1=corp_misc_1,
            corp_misc_2=corp_misc_2,
            corp_misc_3=corp_misc_3,
            corp_misc_4=corp_misc_4,
            corp_misc_5=corp_misc_5,
            corp_misc_6=corp_misc_6,
            corp_misc_7=corp_misc_7,
            corp_misc_8=corp_misc_8,
            corp_misc_9=corp_misc_9,
            corp_misc_10=corp_misc_10,
            corp_misc_11=corp_misc_11,
            corp_misc_12=corp_misc_12,
            corp_misc_13=corp_misc_13,
            corp_misc_14=corp_misc_14,
            corp_misc_15=corp_misc_15,
            corp_misc_16=corp_misc_16,
            corp_misc_17=corp_misc_17,
            corp_misc_18=corp_misc_18,
            corp_misc_19=corp_misc_19,
            corp_misc_20=corp_misc_20,
            fed_tax_id_nbr=fed_tax_id_nbr,
            st_tax_id_nbr=st_tax_id_nbr,
            ts=ts,
        )

        return cocorp

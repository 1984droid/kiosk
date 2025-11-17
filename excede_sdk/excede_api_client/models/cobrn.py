from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="COBRN")


@_attrs_define
class COBRN:
    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    brn_typ: int | Unset = UNSET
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
    tax_id: None | str | Unset = UNSET
    tax_id_exempt: None | str | Unset = UNSET
    bnk_id_rec: None | str | Unset = UNSET
    bnk_id_dsb: None | str | Unset = UNSET
    password: None | str | Unset = UNSET
    set_size: int | Unset = UNSET
    inactive: int | Unset = UNSET
    brn_misc_1: None | str | Unset = UNSET
    brn_misc_2: None | str | Unset = UNSET
    brn_misc_3: None | str | Unset = UNSET
    brn_misc_4: None | str | Unset = UNSET
    brn_misc_5: None | str | Unset = UNSET
    brn_misc_6: None | str | Unset = UNSET
    brn_misc_7: None | str | Unset = UNSET
    brn_misc_8: None | str | Unset = UNSET
    brn_misc_9: None | str | Unset = UNSET
    brn_misc_10: None | str | Unset = UNSET
    brn_misc_11: None | str | Unset = UNSET
    brn_misc_12: None | str | Unset = UNSET
    brn_misc_13: None | str | Unset = UNSET
    brn_misc_14: None | str | Unset = UNSET
    brn_misc_15: None | str | Unset = UNSET
    brn_misc_16: None | str | Unset = UNSET
    brn_misc_17: None | str | Unset = UNSET
    brn_misc_18: None | str | Unset = UNSET
    brn_misc_19: None | str | Unset = UNSET
    brn_misc_20: None | str | Unset = UNSET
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

        brn_typ = self.brn_typ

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

        tax_id: None | str | Unset
        if isinstance(self.tax_id, Unset):
            tax_id = UNSET
        else:
            tax_id = self.tax_id

        tax_id_exempt: None | str | Unset
        if isinstance(self.tax_id_exempt, Unset):
            tax_id_exempt = UNSET
        else:
            tax_id_exempt = self.tax_id_exempt

        bnk_id_rec: None | str | Unset
        if isinstance(self.bnk_id_rec, Unset):
            bnk_id_rec = UNSET
        else:
            bnk_id_rec = self.bnk_id_rec

        bnk_id_dsb: None | str | Unset
        if isinstance(self.bnk_id_dsb, Unset):
            bnk_id_dsb = UNSET
        else:
            bnk_id_dsb = self.bnk_id_dsb

        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        set_size = self.set_size

        inactive = self.inactive

        brn_misc_1: None | str | Unset
        if isinstance(self.brn_misc_1, Unset):
            brn_misc_1 = UNSET
        else:
            brn_misc_1 = self.brn_misc_1

        brn_misc_2: None | str | Unset
        if isinstance(self.brn_misc_2, Unset):
            brn_misc_2 = UNSET
        else:
            brn_misc_2 = self.brn_misc_2

        brn_misc_3: None | str | Unset
        if isinstance(self.brn_misc_3, Unset):
            brn_misc_3 = UNSET
        else:
            brn_misc_3 = self.brn_misc_3

        brn_misc_4: None | str | Unset
        if isinstance(self.brn_misc_4, Unset):
            brn_misc_4 = UNSET
        else:
            brn_misc_4 = self.brn_misc_4

        brn_misc_5: None | str | Unset
        if isinstance(self.brn_misc_5, Unset):
            brn_misc_5 = UNSET
        else:
            brn_misc_5 = self.brn_misc_5

        brn_misc_6: None | str | Unset
        if isinstance(self.brn_misc_6, Unset):
            brn_misc_6 = UNSET
        else:
            brn_misc_6 = self.brn_misc_6

        brn_misc_7: None | str | Unset
        if isinstance(self.brn_misc_7, Unset):
            brn_misc_7 = UNSET
        else:
            brn_misc_7 = self.brn_misc_7

        brn_misc_8: None | str | Unset
        if isinstance(self.brn_misc_8, Unset):
            brn_misc_8 = UNSET
        else:
            brn_misc_8 = self.brn_misc_8

        brn_misc_9: None | str | Unset
        if isinstance(self.brn_misc_9, Unset):
            brn_misc_9 = UNSET
        else:
            brn_misc_9 = self.brn_misc_9

        brn_misc_10: None | str | Unset
        if isinstance(self.brn_misc_10, Unset):
            brn_misc_10 = UNSET
        else:
            brn_misc_10 = self.brn_misc_10

        brn_misc_11: None | str | Unset
        if isinstance(self.brn_misc_11, Unset):
            brn_misc_11 = UNSET
        else:
            brn_misc_11 = self.brn_misc_11

        brn_misc_12: None | str | Unset
        if isinstance(self.brn_misc_12, Unset):
            brn_misc_12 = UNSET
        else:
            brn_misc_12 = self.brn_misc_12

        brn_misc_13: None | str | Unset
        if isinstance(self.brn_misc_13, Unset):
            brn_misc_13 = UNSET
        else:
            brn_misc_13 = self.brn_misc_13

        brn_misc_14: None | str | Unset
        if isinstance(self.brn_misc_14, Unset):
            brn_misc_14 = UNSET
        else:
            brn_misc_14 = self.brn_misc_14

        brn_misc_15: None | str | Unset
        if isinstance(self.brn_misc_15, Unset):
            brn_misc_15 = UNSET
        else:
            brn_misc_15 = self.brn_misc_15

        brn_misc_16: None | str | Unset
        if isinstance(self.brn_misc_16, Unset):
            brn_misc_16 = UNSET
        else:
            brn_misc_16 = self.brn_misc_16

        brn_misc_17: None | str | Unset
        if isinstance(self.brn_misc_17, Unset):
            brn_misc_17 = UNSET
        else:
            brn_misc_17 = self.brn_misc_17

        brn_misc_18: None | str | Unset
        if isinstance(self.brn_misc_18, Unset):
            brn_misc_18 = UNSET
        else:
            brn_misc_18 = self.brn_misc_18

        brn_misc_19: None | str | Unset
        if isinstance(self.brn_misc_19, Unset):
            brn_misc_19 = UNSET
        else:
            brn_misc_19 = self.brn_misc_19

        brn_misc_20: None | str | Unset
        if isinstance(self.brn_misc_20, Unset):
            brn_misc_20 = UNSET
        else:
            brn_misc_20 = self.brn_misc_20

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
        if brn_typ is not UNSET:
            field_dict["BrnTyp"] = brn_typ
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
        if tax_id is not UNSET:
            field_dict["TaxId"] = tax_id
        if tax_id_exempt is not UNSET:
            field_dict["TaxIdExempt"] = tax_id_exempt
        if bnk_id_rec is not UNSET:
            field_dict["BnkIdRec"] = bnk_id_rec
        if bnk_id_dsb is not UNSET:
            field_dict["BnkIdDsb"] = bnk_id_dsb
        if password is not UNSET:
            field_dict["Password"] = password
        if set_size is not UNSET:
            field_dict["SetSize"] = set_size
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if brn_misc_1 is not UNSET:
            field_dict["BrnMisc1"] = brn_misc_1
        if brn_misc_2 is not UNSET:
            field_dict["BrnMisc2"] = brn_misc_2
        if brn_misc_3 is not UNSET:
            field_dict["BrnMisc3"] = brn_misc_3
        if brn_misc_4 is not UNSET:
            field_dict["BrnMisc4"] = brn_misc_4
        if brn_misc_5 is not UNSET:
            field_dict["BrnMisc5"] = brn_misc_5
        if brn_misc_6 is not UNSET:
            field_dict["BrnMisc6"] = brn_misc_6
        if brn_misc_7 is not UNSET:
            field_dict["BrnMisc7"] = brn_misc_7
        if brn_misc_8 is not UNSET:
            field_dict["BrnMisc8"] = brn_misc_8
        if brn_misc_9 is not UNSET:
            field_dict["BrnMisc9"] = brn_misc_9
        if brn_misc_10 is not UNSET:
            field_dict["BrnMisc10"] = brn_misc_10
        if brn_misc_11 is not UNSET:
            field_dict["BrnMisc11"] = brn_misc_11
        if brn_misc_12 is not UNSET:
            field_dict["BrnMisc12"] = brn_misc_12
        if brn_misc_13 is not UNSET:
            field_dict["BrnMisc13"] = brn_misc_13
        if brn_misc_14 is not UNSET:
            field_dict["BrnMisc14"] = brn_misc_14
        if brn_misc_15 is not UNSET:
            field_dict["BrnMisc15"] = brn_misc_15
        if brn_misc_16 is not UNSET:
            field_dict["BrnMisc16"] = brn_misc_16
        if brn_misc_17 is not UNSET:
            field_dict["BrnMisc17"] = brn_misc_17
        if brn_misc_18 is not UNSET:
            field_dict["BrnMisc18"] = brn_misc_18
        if brn_misc_19 is not UNSET:
            field_dict["BrnMisc19"] = brn_misc_19
        if brn_misc_20 is not UNSET:
            field_dict["BrnMisc20"] = brn_misc_20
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

        brn_typ = d.pop("BrnTyp", UNSET)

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

        def _parse_tax_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id = _parse_tax_id(d.pop("TaxId", UNSET))

        def _parse_tax_id_exempt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_id_exempt = _parse_tax_id_exempt(d.pop("TaxIdExempt", UNSET))

        def _parse_bnk_id_rec(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bnk_id_rec = _parse_bnk_id_rec(d.pop("BnkIdRec", UNSET))

        def _parse_bnk_id_dsb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bnk_id_dsb = _parse_bnk_id_dsb(d.pop("BnkIdDsb", UNSET))

        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("Password", UNSET))

        set_size = d.pop("SetSize", UNSET)

        inactive = d.pop("Inactive", UNSET)

        def _parse_brn_misc_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_1 = _parse_brn_misc_1(d.pop("BrnMisc1", UNSET))

        def _parse_brn_misc_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_2 = _parse_brn_misc_2(d.pop("BrnMisc2", UNSET))

        def _parse_brn_misc_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_3 = _parse_brn_misc_3(d.pop("BrnMisc3", UNSET))

        def _parse_brn_misc_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_4 = _parse_brn_misc_4(d.pop("BrnMisc4", UNSET))

        def _parse_brn_misc_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_5 = _parse_brn_misc_5(d.pop("BrnMisc5", UNSET))

        def _parse_brn_misc_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_6 = _parse_brn_misc_6(d.pop("BrnMisc6", UNSET))

        def _parse_brn_misc_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_7 = _parse_brn_misc_7(d.pop("BrnMisc7", UNSET))

        def _parse_brn_misc_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_8 = _parse_brn_misc_8(d.pop("BrnMisc8", UNSET))

        def _parse_brn_misc_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_9 = _parse_brn_misc_9(d.pop("BrnMisc9", UNSET))

        def _parse_brn_misc_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_10 = _parse_brn_misc_10(d.pop("BrnMisc10", UNSET))

        def _parse_brn_misc_11(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_11 = _parse_brn_misc_11(d.pop("BrnMisc11", UNSET))

        def _parse_brn_misc_12(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_12 = _parse_brn_misc_12(d.pop("BrnMisc12", UNSET))

        def _parse_brn_misc_13(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_13 = _parse_brn_misc_13(d.pop("BrnMisc13", UNSET))

        def _parse_brn_misc_14(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_14 = _parse_brn_misc_14(d.pop("BrnMisc14", UNSET))

        def _parse_brn_misc_15(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_15 = _parse_brn_misc_15(d.pop("BrnMisc15", UNSET))

        def _parse_brn_misc_16(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_16 = _parse_brn_misc_16(d.pop("BrnMisc16", UNSET))

        def _parse_brn_misc_17(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_17 = _parse_brn_misc_17(d.pop("BrnMisc17", UNSET))

        def _parse_brn_misc_18(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_18 = _parse_brn_misc_18(d.pop("BrnMisc18", UNSET))

        def _parse_brn_misc_19(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_19 = _parse_brn_misc_19(d.pop("BrnMisc19", UNSET))

        def _parse_brn_misc_20(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brn_misc_20 = _parse_brn_misc_20(d.pop("BrnMisc20", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cobrn = cls(
            id=id,
            name=name,
            brn_typ=brn_typ,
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
            tax_id=tax_id,
            tax_id_exempt=tax_id_exempt,
            bnk_id_rec=bnk_id_rec,
            bnk_id_dsb=bnk_id_dsb,
            password=password,
            set_size=set_size,
            inactive=inactive,
            brn_misc_1=brn_misc_1,
            brn_misc_2=brn_misc_2,
            brn_misc_3=brn_misc_3,
            brn_misc_4=brn_misc_4,
            brn_misc_5=brn_misc_5,
            brn_misc_6=brn_misc_6,
            brn_misc_7=brn_misc_7,
            brn_misc_8=brn_misc_8,
            brn_misc_9=brn_misc_9,
            brn_misc_10=brn_misc_10,
            brn_misc_11=brn_misc_11,
            brn_misc_12=brn_misc_12,
            brn_misc_13=brn_misc_13,
            brn_misc_14=brn_misc_14,
            brn_misc_15=brn_misc_15,
            brn_misc_16=brn_misc_16,
            brn_misc_17=brn_misc_17,
            brn_misc_18=brn_misc_18,
            brn_misc_19=brn_misc_19,
            brn_misc_20=brn_misc_20,
            ts=ts,
        )

        return cobrn

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="COCUSCRM")


@_attrs_define
class COCUSCRM:
    id: int | Unset = UNSET
    cus_id: None | str | Unset = UNSET
    emp_id: None | str | Unset = UNSET
    source: int | Unset = UNSET
    disposition: int | Unset = UNSET
    hobbies: None | str | Unset = UNSET
    phase_1: int | Unset = UNSET
    phase_2: int | Unset = UNSET
    phase_3: int | Unset = UNSET
    phase_4: int | Unset = UNSET
    phase_5: int | Unset = UNSET
    phase_6: int | Unset = UNSET
    phase_7: int | Unset = UNSET
    stage: int | Unset = UNSET
    make: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    model_year: None | str | Unset = UNSET
    series: None | str | Unset = UNSET
    body_style: None | str | Unset = UNSET
    condition: int | Unset = UNSET
    transmission: None | str | Unset = UNSET
    unt_id: None | str | Unset = UNSET
    trade_model_year: None | str | Unset = UNSET
    trade_make: None | str | Unset = UNSET
    trade_model: None | str | Unset = UNSET
    trade_color: None | str | Unset = UNSET
    amt_trade_lien: float | Unset = UNSET
    amt_trade_actual: float | Unset = UNSET
    trade_appraiser: None | str | Unset = UNSET
    inactive: int | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        cus_id: None | str | Unset
        if isinstance(self.cus_id, Unset):
            cus_id = UNSET
        else:
            cus_id = self.cus_id

        emp_id: None | str | Unset
        if isinstance(self.emp_id, Unset):
            emp_id = UNSET
        else:
            emp_id = self.emp_id

        source = self.source

        disposition = self.disposition

        hobbies: None | str | Unset
        if isinstance(self.hobbies, Unset):
            hobbies = UNSET
        else:
            hobbies = self.hobbies

        phase_1 = self.phase_1

        phase_2 = self.phase_2

        phase_3 = self.phase_3

        phase_4 = self.phase_4

        phase_5 = self.phase_5

        phase_6 = self.phase_6

        phase_7 = self.phase_7

        stage = self.stage

        make: None | str | Unset
        if isinstance(self.make, Unset):
            make = UNSET
        else:
            make = self.make

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        model_year: None | str | Unset
        if isinstance(self.model_year, Unset):
            model_year = UNSET
        else:
            model_year = self.model_year

        series: None | str | Unset
        if isinstance(self.series, Unset):
            series = UNSET
        else:
            series = self.series

        body_style: None | str | Unset
        if isinstance(self.body_style, Unset):
            body_style = UNSET
        else:
            body_style = self.body_style

        condition = self.condition

        transmission: None | str | Unset
        if isinstance(self.transmission, Unset):
            transmission = UNSET
        else:
            transmission = self.transmission

        unt_id: None | str | Unset
        if isinstance(self.unt_id, Unset):
            unt_id = UNSET
        else:
            unt_id = self.unt_id

        trade_model_year: None | str | Unset
        if isinstance(self.trade_model_year, Unset):
            trade_model_year = UNSET
        else:
            trade_model_year = self.trade_model_year

        trade_make: None | str | Unset
        if isinstance(self.trade_make, Unset):
            trade_make = UNSET
        else:
            trade_make = self.trade_make

        trade_model: None | str | Unset
        if isinstance(self.trade_model, Unset):
            trade_model = UNSET
        else:
            trade_model = self.trade_model

        trade_color: None | str | Unset
        if isinstance(self.trade_color, Unset):
            trade_color = UNSET
        else:
            trade_color = self.trade_color

        amt_trade_lien = self.amt_trade_lien

        amt_trade_actual = self.amt_trade_actual

        trade_appraiser: None | str | Unset
        if isinstance(self.trade_appraiser, Unset):
            trade_appraiser = UNSET
        else:
            trade_appraiser = self.trade_appraiser

        inactive = self.inactive

        date_create: str | Unset = UNSET
        if not isinstance(self.date_create, Unset):
            date_create = self.date_create.isoformat()

        date_update: str | Unset = UNSET
        if not isinstance(self.date_update, Unset):
            date_update = self.date_update.isoformat()

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if cus_id is not UNSET:
            field_dict["CusId"] = cus_id
        if emp_id is not UNSET:
            field_dict["EmpId"] = emp_id
        if source is not UNSET:
            field_dict["Source"] = source
        if disposition is not UNSET:
            field_dict["Disposition"] = disposition
        if hobbies is not UNSET:
            field_dict["Hobbies"] = hobbies
        if phase_1 is not UNSET:
            field_dict["Phase1"] = phase_1
        if phase_2 is not UNSET:
            field_dict["Phase2"] = phase_2
        if phase_3 is not UNSET:
            field_dict["Phase3"] = phase_3
        if phase_4 is not UNSET:
            field_dict["Phase4"] = phase_4
        if phase_5 is not UNSET:
            field_dict["Phase5"] = phase_5
        if phase_6 is not UNSET:
            field_dict["Phase6"] = phase_6
        if phase_7 is not UNSET:
            field_dict["Phase7"] = phase_7
        if stage is not UNSET:
            field_dict["Stage"] = stage
        if make is not UNSET:
            field_dict["Make"] = make
        if model is not UNSET:
            field_dict["Model"] = model
        if model_year is not UNSET:
            field_dict["ModelYear"] = model_year
        if series is not UNSET:
            field_dict["Series"] = series
        if body_style is not UNSET:
            field_dict["BodyStyle"] = body_style
        if condition is not UNSET:
            field_dict["Condition"] = condition
        if transmission is not UNSET:
            field_dict["Transmission"] = transmission
        if unt_id is not UNSET:
            field_dict["UntId"] = unt_id
        if trade_model_year is not UNSET:
            field_dict["TradeModelYear"] = trade_model_year
        if trade_make is not UNSET:
            field_dict["TradeMake"] = trade_make
        if trade_model is not UNSET:
            field_dict["TradeModel"] = trade_model
        if trade_color is not UNSET:
            field_dict["TradeColor"] = trade_color
        if amt_trade_lien is not UNSET:
            field_dict["AmtTradeLien"] = amt_trade_lien
        if amt_trade_actual is not UNSET:
            field_dict["AmtTradeActual"] = amt_trade_actual
        if trade_appraiser is not UNSET:
            field_dict["TradeAppraiser"] = trade_appraiser
        if inactive is not UNSET:
            field_dict["Inactive"] = inactive
        if date_create is not UNSET:
            field_dict["DateCreate"] = date_create
        if date_update is not UNSET:
            field_dict["DateUpdate"] = date_update
        if ts is not UNSET:
            field_dict["TS"] = ts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_cus_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cus_id = _parse_cus_id(d.pop("CusId", UNSET))

        def _parse_emp_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emp_id = _parse_emp_id(d.pop("EmpId", UNSET))

        source = d.pop("Source", UNSET)

        disposition = d.pop("Disposition", UNSET)

        def _parse_hobbies(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hobbies = _parse_hobbies(d.pop("Hobbies", UNSET))

        phase_1 = d.pop("Phase1", UNSET)

        phase_2 = d.pop("Phase2", UNSET)

        phase_3 = d.pop("Phase3", UNSET)

        phase_4 = d.pop("Phase4", UNSET)

        phase_5 = d.pop("Phase5", UNSET)

        phase_6 = d.pop("Phase6", UNSET)

        phase_7 = d.pop("Phase7", UNSET)

        stage = d.pop("Stage", UNSET)

        def _parse_make(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        make = _parse_make(d.pop("Make", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("Model", UNSET))

        def _parse_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_year = _parse_model_year(d.pop("ModelYear", UNSET))

        def _parse_series(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        series = _parse_series(d.pop("Series", UNSET))

        def _parse_body_style(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body_style = _parse_body_style(d.pop("BodyStyle", UNSET))

        condition = d.pop("Condition", UNSET)

        def _parse_transmission(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transmission = _parse_transmission(d.pop("Transmission", UNSET))

        def _parse_unt_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unt_id = _parse_unt_id(d.pop("UntId", UNSET))

        def _parse_trade_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_model_year = _parse_trade_model_year(d.pop("TradeModelYear", UNSET))

        def _parse_trade_make(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_make = _parse_trade_make(d.pop("TradeMake", UNSET))

        def _parse_trade_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_model = _parse_trade_model(d.pop("TradeModel", UNSET))

        def _parse_trade_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_color = _parse_trade_color(d.pop("TradeColor", UNSET))

        amt_trade_lien = d.pop("AmtTradeLien", UNSET)

        amt_trade_actual = d.pop("AmtTradeActual", UNSET)

        def _parse_trade_appraiser(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trade_appraiser = _parse_trade_appraiser(d.pop("TradeAppraiser", UNSET))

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

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        cocuscrm = cls(
            id=id,
            cus_id=cus_id,
            emp_id=emp_id,
            source=source,
            disposition=disposition,
            hobbies=hobbies,
            phase_1=phase_1,
            phase_2=phase_2,
            phase_3=phase_3,
            phase_4=phase_4,
            phase_5=phase_5,
            phase_6=phase_6,
            phase_7=phase_7,
            stage=stage,
            make=make,
            model=model,
            model_year=model_year,
            series=series,
            body_style=body_style,
            condition=condition,
            transmission=transmission,
            unt_id=unt_id,
            trade_model_year=trade_model_year,
            trade_make=trade_make,
            trade_model=trade_model,
            trade_color=trade_color,
            amt_trade_lien=amt_trade_lien,
            amt_trade_actual=amt_trade_actual,
            trade_appraiser=trade_appraiser,
            inactive=inactive,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return cocuscrm

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="VHTAP")


@_attrs_define
class VHTAP:
    id: None | str | Unset = UNSET
    make: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    series: None | str | Unset = UNSET
    body_style: None | str | Unset = UNSET
    transmission: None | str | Unset = UNSET
    cylinders: int | Unset = UNSET
    vehicle_typ: None | str | Unset = UNSET
    gvw: int | Unset = UNSET
    model_year: None | str | Unset = UNSET
    drive_wheels: None | str | Unset = UNSET
    displacement: None | str | Unset = UNSET
    fuel_typ: None | str | Unset = UNSET
    carburetion: None | str | Unset = UNSET
    gvwr: None | str | Unset = UNSET
    series_wheelbase: int | Unset = UNSET
    longest_wheelbase: int | Unset = UNSET
    tire_size: None | str | Unset = UNSET
    ton_rating: None | str | Unset = UNSET
    amt_list_price: float | Unset = UNSET
    high_performance: None | str | Unset = UNSET
    driving_wheels: None | str | Unset = UNSET
    air_conditioning: None | str | Unset = UNSET
    power_steering: None | str | Unset = UNSET
    power_brakes: None | str | Unset = UNSET
    power_windows: None | str | Unset = UNSET
    tilt_wheel: None | str | Unset = UNSET
    roof: None | str | Unset = UNSET
    radio: None | str | Unset = UNSET
    optional_radio_1: None | str | Unset = UNSET
    optional_radio_2: None | str | Unset = UNSET
    optional_transmission_1: None | str | Unset = UNSET
    optional_transmission_2: None | str | Unset = UNSET
    anti_lock_brakes: None | str | Unset = UNSET
    security_system: None | str | Unset = UNSET
    daytime_running_lights: None | str | Unset = UNSET
    engine_mfr: None | str | Unset = UNSET
    engine_model: None | str | Unset = UNSET
    restraint_typ: None | str | Unset = UNSET
    cab_config: None | str | Unset = UNSET
    front_axle: None | str | Unset = UNSET
    rear_axle: None | str | Unset = UNSET
    brakes: None | str | Unset = UNSET
    engine_typ: None | str | Unset = UNSET
    trailer_typ: None | str | Unset = UNSET
    trailer_axles: None | str | Unset = UNSET
    trailer_length: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    engine: None | str | Unset = UNSET
    date_create: datetime.datetime | Unset = UNSET
    date_update: datetime.datetime | Unset = UNSET
    ts: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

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

        transmission: None | str | Unset
        if isinstance(self.transmission, Unset):
            transmission = UNSET
        else:
            transmission = self.transmission

        cylinders = self.cylinders

        vehicle_typ: None | str | Unset
        if isinstance(self.vehicle_typ, Unset):
            vehicle_typ = UNSET
        else:
            vehicle_typ = self.vehicle_typ

        gvw = self.gvw

        model_year: None | str | Unset
        if isinstance(self.model_year, Unset):
            model_year = UNSET
        else:
            model_year = self.model_year

        drive_wheels: None | str | Unset
        if isinstance(self.drive_wheels, Unset):
            drive_wheels = UNSET
        else:
            drive_wheels = self.drive_wheels

        displacement: None | str | Unset
        if isinstance(self.displacement, Unset):
            displacement = UNSET
        else:
            displacement = self.displacement

        fuel_typ: None | str | Unset
        if isinstance(self.fuel_typ, Unset):
            fuel_typ = UNSET
        else:
            fuel_typ = self.fuel_typ

        carburetion: None | str | Unset
        if isinstance(self.carburetion, Unset):
            carburetion = UNSET
        else:
            carburetion = self.carburetion

        gvwr: None | str | Unset
        if isinstance(self.gvwr, Unset):
            gvwr = UNSET
        else:
            gvwr = self.gvwr

        series_wheelbase = self.series_wheelbase

        longest_wheelbase = self.longest_wheelbase

        tire_size: None | str | Unset
        if isinstance(self.tire_size, Unset):
            tire_size = UNSET
        else:
            tire_size = self.tire_size

        ton_rating: None | str | Unset
        if isinstance(self.ton_rating, Unset):
            ton_rating = UNSET
        else:
            ton_rating = self.ton_rating

        amt_list_price = self.amt_list_price

        high_performance: None | str | Unset
        if isinstance(self.high_performance, Unset):
            high_performance = UNSET
        else:
            high_performance = self.high_performance

        driving_wheels: None | str | Unset
        if isinstance(self.driving_wheels, Unset):
            driving_wheels = UNSET
        else:
            driving_wheels = self.driving_wheels

        air_conditioning: None | str | Unset
        if isinstance(self.air_conditioning, Unset):
            air_conditioning = UNSET
        else:
            air_conditioning = self.air_conditioning

        power_steering: None | str | Unset
        if isinstance(self.power_steering, Unset):
            power_steering = UNSET
        else:
            power_steering = self.power_steering

        power_brakes: None | str | Unset
        if isinstance(self.power_brakes, Unset):
            power_brakes = UNSET
        else:
            power_brakes = self.power_brakes

        power_windows: None | str | Unset
        if isinstance(self.power_windows, Unset):
            power_windows = UNSET
        else:
            power_windows = self.power_windows

        tilt_wheel: None | str | Unset
        if isinstance(self.tilt_wheel, Unset):
            tilt_wheel = UNSET
        else:
            tilt_wheel = self.tilt_wheel

        roof: None | str | Unset
        if isinstance(self.roof, Unset):
            roof = UNSET
        else:
            roof = self.roof

        radio: None | str | Unset
        if isinstance(self.radio, Unset):
            radio = UNSET
        else:
            radio = self.radio

        optional_radio_1: None | str | Unset
        if isinstance(self.optional_radio_1, Unset):
            optional_radio_1 = UNSET
        else:
            optional_radio_1 = self.optional_radio_1

        optional_radio_2: None | str | Unset
        if isinstance(self.optional_radio_2, Unset):
            optional_radio_2 = UNSET
        else:
            optional_radio_2 = self.optional_radio_2

        optional_transmission_1: None | str | Unset
        if isinstance(self.optional_transmission_1, Unset):
            optional_transmission_1 = UNSET
        else:
            optional_transmission_1 = self.optional_transmission_1

        optional_transmission_2: None | str | Unset
        if isinstance(self.optional_transmission_2, Unset):
            optional_transmission_2 = UNSET
        else:
            optional_transmission_2 = self.optional_transmission_2

        anti_lock_brakes: None | str | Unset
        if isinstance(self.anti_lock_brakes, Unset):
            anti_lock_brakes = UNSET
        else:
            anti_lock_brakes = self.anti_lock_brakes

        security_system: None | str | Unset
        if isinstance(self.security_system, Unset):
            security_system = UNSET
        else:
            security_system = self.security_system

        daytime_running_lights: None | str | Unset
        if isinstance(self.daytime_running_lights, Unset):
            daytime_running_lights = UNSET
        else:
            daytime_running_lights = self.daytime_running_lights

        engine_mfr: None | str | Unset
        if isinstance(self.engine_mfr, Unset):
            engine_mfr = UNSET
        else:
            engine_mfr = self.engine_mfr

        engine_model: None | str | Unset
        if isinstance(self.engine_model, Unset):
            engine_model = UNSET
        else:
            engine_model = self.engine_model

        restraint_typ: None | str | Unset
        if isinstance(self.restraint_typ, Unset):
            restraint_typ = UNSET
        else:
            restraint_typ = self.restraint_typ

        cab_config: None | str | Unset
        if isinstance(self.cab_config, Unset):
            cab_config = UNSET
        else:
            cab_config = self.cab_config

        front_axle: None | str | Unset
        if isinstance(self.front_axle, Unset):
            front_axle = UNSET
        else:
            front_axle = self.front_axle

        rear_axle: None | str | Unset
        if isinstance(self.rear_axle, Unset):
            rear_axle = UNSET
        else:
            rear_axle = self.rear_axle

        brakes: None | str | Unset
        if isinstance(self.brakes, Unset):
            brakes = UNSET
        else:
            brakes = self.brakes

        engine_typ: None | str | Unset
        if isinstance(self.engine_typ, Unset):
            engine_typ = UNSET
        else:
            engine_typ = self.engine_typ

        trailer_typ: None | str | Unset
        if isinstance(self.trailer_typ, Unset):
            trailer_typ = UNSET
        else:
            trailer_typ = self.trailer_typ

        trailer_axles: None | str | Unset
        if isinstance(self.trailer_axles, Unset):
            trailer_axles = UNSET
        else:
            trailer_axles = self.trailer_axles

        trailer_length: None | str | Unset
        if isinstance(self.trailer_length, Unset):
            trailer_length = UNSET
        else:
            trailer_length = self.trailer_length

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        engine: None | str | Unset
        if isinstance(self.engine, Unset):
            engine = UNSET
        else:
            engine = self.engine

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
        if make is not UNSET:
            field_dict["Make"] = make
        if model is not UNSET:
            field_dict["Model"] = model
        if series is not UNSET:
            field_dict["Series"] = series
        if body_style is not UNSET:
            field_dict["BodyStyle"] = body_style
        if transmission is not UNSET:
            field_dict["Transmission"] = transmission
        if cylinders is not UNSET:
            field_dict["Cylinders"] = cylinders
        if vehicle_typ is not UNSET:
            field_dict["VehicleTyp"] = vehicle_typ
        if gvw is not UNSET:
            field_dict["GVW"] = gvw
        if model_year is not UNSET:
            field_dict["ModelYear"] = model_year
        if drive_wheels is not UNSET:
            field_dict["DriveWheels"] = drive_wheels
        if displacement is not UNSET:
            field_dict["Displacement"] = displacement
        if fuel_typ is not UNSET:
            field_dict["FuelTyp"] = fuel_typ
        if carburetion is not UNSET:
            field_dict["Carburetion"] = carburetion
        if gvwr is not UNSET:
            field_dict["GVWR"] = gvwr
        if series_wheelbase is not UNSET:
            field_dict["SeriesWheelbase"] = series_wheelbase
        if longest_wheelbase is not UNSET:
            field_dict["LongestWheelbase"] = longest_wheelbase
        if tire_size is not UNSET:
            field_dict["TireSize"] = tire_size
        if ton_rating is not UNSET:
            field_dict["TonRating"] = ton_rating
        if amt_list_price is not UNSET:
            field_dict["AmtListPrice"] = amt_list_price
        if high_performance is not UNSET:
            field_dict["HighPerformance"] = high_performance
        if driving_wheels is not UNSET:
            field_dict["DrivingWheels"] = driving_wheels
        if air_conditioning is not UNSET:
            field_dict["AirConditioning"] = air_conditioning
        if power_steering is not UNSET:
            field_dict["PowerSteering"] = power_steering
        if power_brakes is not UNSET:
            field_dict["PowerBrakes"] = power_brakes
        if power_windows is not UNSET:
            field_dict["PowerWindows"] = power_windows
        if tilt_wheel is not UNSET:
            field_dict["TiltWheel"] = tilt_wheel
        if roof is not UNSET:
            field_dict["Roof"] = roof
        if radio is not UNSET:
            field_dict["Radio"] = radio
        if optional_radio_1 is not UNSET:
            field_dict["OptionalRadio1"] = optional_radio_1
        if optional_radio_2 is not UNSET:
            field_dict["OptionalRadio2"] = optional_radio_2
        if optional_transmission_1 is not UNSET:
            field_dict["OptionalTransmission1"] = optional_transmission_1
        if optional_transmission_2 is not UNSET:
            field_dict["OptionalTransmission2"] = optional_transmission_2
        if anti_lock_brakes is not UNSET:
            field_dict["AntiLockBrakes"] = anti_lock_brakes
        if security_system is not UNSET:
            field_dict["SecuritySystem"] = security_system
        if daytime_running_lights is not UNSET:
            field_dict["DaytimeRunningLights"] = daytime_running_lights
        if engine_mfr is not UNSET:
            field_dict["EngineMfr"] = engine_mfr
        if engine_model is not UNSET:
            field_dict["EngineModel"] = engine_model
        if restraint_typ is not UNSET:
            field_dict["RestraintTyp"] = restraint_typ
        if cab_config is not UNSET:
            field_dict["CabConfig"] = cab_config
        if front_axle is not UNSET:
            field_dict["FrontAxle"] = front_axle
        if rear_axle is not UNSET:
            field_dict["RearAxle"] = rear_axle
        if brakes is not UNSET:
            field_dict["Brakes"] = brakes
        if engine_typ is not UNSET:
            field_dict["EngineTyp"] = engine_typ
        if trailer_typ is not UNSET:
            field_dict["TrailerTyp"] = trailer_typ
        if trailer_axles is not UNSET:
            field_dict["TrailerAxles"] = trailer_axles
        if trailer_length is not UNSET:
            field_dict["TrailerLength"] = trailer_length
        if country is not UNSET:
            field_dict["Country"] = country
        if engine is not UNSET:
            field_dict["Engine"] = engine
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

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("Id", UNSET))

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

        def _parse_transmission(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transmission = _parse_transmission(d.pop("Transmission", UNSET))

        cylinders = d.pop("Cylinders", UNSET)

        def _parse_vehicle_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_typ = _parse_vehicle_typ(d.pop("VehicleTyp", UNSET))

        gvw = d.pop("GVW", UNSET)

        def _parse_model_year(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_year = _parse_model_year(d.pop("ModelYear", UNSET))

        def _parse_drive_wheels(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        drive_wheels = _parse_drive_wheels(d.pop("DriveWheels", UNSET))

        def _parse_displacement(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        displacement = _parse_displacement(d.pop("Displacement", UNSET))

        def _parse_fuel_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fuel_typ = _parse_fuel_typ(d.pop("FuelTyp", UNSET))

        def _parse_carburetion(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carburetion = _parse_carburetion(d.pop("Carburetion", UNSET))

        def _parse_gvwr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gvwr = _parse_gvwr(d.pop("GVWR", UNSET))

        series_wheelbase = d.pop("SeriesWheelbase", UNSET)

        longest_wheelbase = d.pop("LongestWheelbase", UNSET)

        def _parse_tire_size(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tire_size = _parse_tire_size(d.pop("TireSize", UNSET))

        def _parse_ton_rating(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ton_rating = _parse_ton_rating(d.pop("TonRating", UNSET))

        amt_list_price = d.pop("AmtListPrice", UNSET)

        def _parse_high_performance(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        high_performance = _parse_high_performance(d.pop("HighPerformance", UNSET))

        def _parse_driving_wheels(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        driving_wheels = _parse_driving_wheels(d.pop("DrivingWheels", UNSET))

        def _parse_air_conditioning(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        air_conditioning = _parse_air_conditioning(d.pop("AirConditioning", UNSET))

        def _parse_power_steering(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        power_steering = _parse_power_steering(d.pop("PowerSteering", UNSET))

        def _parse_power_brakes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        power_brakes = _parse_power_brakes(d.pop("PowerBrakes", UNSET))

        def _parse_power_windows(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        power_windows = _parse_power_windows(d.pop("PowerWindows", UNSET))

        def _parse_tilt_wheel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tilt_wheel = _parse_tilt_wheel(d.pop("TiltWheel", UNSET))

        def _parse_roof(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        roof = _parse_roof(d.pop("Roof", UNSET))

        def _parse_radio(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        radio = _parse_radio(d.pop("Radio", UNSET))

        def _parse_optional_radio_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        optional_radio_1 = _parse_optional_radio_1(d.pop("OptionalRadio1", UNSET))

        def _parse_optional_radio_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        optional_radio_2 = _parse_optional_radio_2(d.pop("OptionalRadio2", UNSET))

        def _parse_optional_transmission_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        optional_transmission_1 = _parse_optional_transmission_1(d.pop("OptionalTransmission1", UNSET))

        def _parse_optional_transmission_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        optional_transmission_2 = _parse_optional_transmission_2(d.pop("OptionalTransmission2", UNSET))

        def _parse_anti_lock_brakes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        anti_lock_brakes = _parse_anti_lock_brakes(d.pop("AntiLockBrakes", UNSET))

        def _parse_security_system(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        security_system = _parse_security_system(d.pop("SecuritySystem", UNSET))

        def _parse_daytime_running_lights(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        daytime_running_lights = _parse_daytime_running_lights(d.pop("DaytimeRunningLights", UNSET))

        def _parse_engine_mfr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_mfr = _parse_engine_mfr(d.pop("EngineMfr", UNSET))

        def _parse_engine_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_model = _parse_engine_model(d.pop("EngineModel", UNSET))

        def _parse_restraint_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        restraint_typ = _parse_restraint_typ(d.pop("RestraintTyp", UNSET))

        def _parse_cab_config(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cab_config = _parse_cab_config(d.pop("CabConfig", UNSET))

        def _parse_front_axle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        front_axle = _parse_front_axle(d.pop("FrontAxle", UNSET))

        def _parse_rear_axle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rear_axle = _parse_rear_axle(d.pop("RearAxle", UNSET))

        def _parse_brakes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brakes = _parse_brakes(d.pop("Brakes", UNSET))

        def _parse_engine_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_typ = _parse_engine_typ(d.pop("EngineTyp", UNSET))

        def _parse_trailer_typ(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trailer_typ = _parse_trailer_typ(d.pop("TrailerTyp", UNSET))

        def _parse_trailer_axles(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trailer_axles = _parse_trailer_axles(d.pop("TrailerAxles", UNSET))

        def _parse_trailer_length(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trailer_length = _parse_trailer_length(d.pop("TrailerLength", UNSET))

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("Country", UNSET))

        def _parse_engine(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine = _parse_engine(d.pop("Engine", UNSET))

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

        vhtap = cls(
            id=id,
            make=make,
            model=model,
            series=series,
            body_style=body_style,
            transmission=transmission,
            cylinders=cylinders,
            vehicle_typ=vehicle_typ,
            gvw=gvw,
            model_year=model_year,
            drive_wheels=drive_wheels,
            displacement=displacement,
            fuel_typ=fuel_typ,
            carburetion=carburetion,
            gvwr=gvwr,
            series_wheelbase=series_wheelbase,
            longest_wheelbase=longest_wheelbase,
            tire_size=tire_size,
            ton_rating=ton_rating,
            amt_list_price=amt_list_price,
            high_performance=high_performance,
            driving_wheels=driving_wheels,
            air_conditioning=air_conditioning,
            power_steering=power_steering,
            power_brakes=power_brakes,
            power_windows=power_windows,
            tilt_wheel=tilt_wheel,
            roof=roof,
            radio=radio,
            optional_radio_1=optional_radio_1,
            optional_radio_2=optional_radio_2,
            optional_transmission_1=optional_transmission_1,
            optional_transmission_2=optional_transmission_2,
            anti_lock_brakes=anti_lock_brakes,
            security_system=security_system,
            daytime_running_lights=daytime_running_lights,
            engine_mfr=engine_mfr,
            engine_model=engine_model,
            restraint_typ=restraint_typ,
            cab_config=cab_config,
            front_axle=front_axle,
            rear_axle=rear_axle,
            brakes=brakes,
            engine_typ=engine_typ,
            trailer_typ=trailer_typ,
            trailer_axles=trailer_axles,
            trailer_length=trailer_length,
            country=country,
            engine=engine,
            date_create=date_create,
            date_update=date_update,
            ts=ts,
        )

        return vhtap

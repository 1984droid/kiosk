from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.telematic_partner import TelematicPartner
from ..types import UNSET, Unset

T = TypeVar("T", bound="Telematic")


@_attrs_define
class Telematic:
    telematic_partner: TelematicPartner | Unset = UNSET
    telematic_partner_id: int | Unset = UNSET
    transaction_id: None | str | Unset = UNSET
    device_number: None | str | Unset = UNSET
    transmission_date: None | str | Unset = UNSET
    vin: None | str | Unset = UNSET
    vehicle_id: None | str | Unset = UNSET
    vehicle_name: None | str | Unset = UNSET
    vehicle_latitude: None | str | Unset = UNSET
    vehicle_longitude: None | str | Unset = UNSET
    company_name: None | str | Unset = UNSET
    company_id: None | str | Unset = UNSET
    status_code: None | str | Unset = UNSET
    status_description: None | str | Unset = UNSET
    engine_odometer_miles: None | str | Unset = UNSET
    engine_odometer_kilometers: None | str | Unset = UNSET
    engine_hours: None | str | Unset = UNSET
    fuel_used: None | str | Unset = UNSET
    power_take_off_hours: None | str | Unset = UNSET
    stand_by_hours: None | str | Unset = UNSET
    reefer_hours: None | str | Unset = UNSET
    apu_hours: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        telematic_partner: str | Unset = UNSET
        if not isinstance(self.telematic_partner, Unset):
            telematic_partner = self.telematic_partner.value

        telematic_partner_id = self.telematic_partner_id

        transaction_id: None | str | Unset
        if isinstance(self.transaction_id, Unset):
            transaction_id = UNSET
        else:
            transaction_id = self.transaction_id

        device_number: None | str | Unset
        if isinstance(self.device_number, Unset):
            device_number = UNSET
        else:
            device_number = self.device_number

        transmission_date: None | str | Unset
        if isinstance(self.transmission_date, Unset):
            transmission_date = UNSET
        else:
            transmission_date = self.transmission_date

        vin: None | str | Unset
        if isinstance(self.vin, Unset):
            vin = UNSET
        else:
            vin = self.vin

        vehicle_id: None | str | Unset
        if isinstance(self.vehicle_id, Unset):
            vehicle_id = UNSET
        else:
            vehicle_id = self.vehicle_id

        vehicle_name: None | str | Unset
        if isinstance(self.vehicle_name, Unset):
            vehicle_name = UNSET
        else:
            vehicle_name = self.vehicle_name

        vehicle_latitude: None | str | Unset
        if isinstance(self.vehicle_latitude, Unset):
            vehicle_latitude = UNSET
        else:
            vehicle_latitude = self.vehicle_latitude

        vehicle_longitude: None | str | Unset
        if isinstance(self.vehicle_longitude, Unset):
            vehicle_longitude = UNSET
        else:
            vehicle_longitude = self.vehicle_longitude

        company_name: None | str | Unset
        if isinstance(self.company_name, Unset):
            company_name = UNSET
        else:
            company_name = self.company_name

        company_id: None | str | Unset
        if isinstance(self.company_id, Unset):
            company_id = UNSET
        else:
            company_id = self.company_id

        status_code: None | str | Unset
        if isinstance(self.status_code, Unset):
            status_code = UNSET
        else:
            status_code = self.status_code

        status_description: None | str | Unset
        if isinstance(self.status_description, Unset):
            status_description = UNSET
        else:
            status_description = self.status_description

        engine_odometer_miles: None | str | Unset
        if isinstance(self.engine_odometer_miles, Unset):
            engine_odometer_miles = UNSET
        else:
            engine_odometer_miles = self.engine_odometer_miles

        engine_odometer_kilometers: None | str | Unset
        if isinstance(self.engine_odometer_kilometers, Unset):
            engine_odometer_kilometers = UNSET
        else:
            engine_odometer_kilometers = self.engine_odometer_kilometers

        engine_hours: None | str | Unset
        if isinstance(self.engine_hours, Unset):
            engine_hours = UNSET
        else:
            engine_hours = self.engine_hours

        fuel_used: None | str | Unset
        if isinstance(self.fuel_used, Unset):
            fuel_used = UNSET
        else:
            fuel_used = self.fuel_used

        power_take_off_hours: None | str | Unset
        if isinstance(self.power_take_off_hours, Unset):
            power_take_off_hours = UNSET
        else:
            power_take_off_hours = self.power_take_off_hours

        stand_by_hours: None | str | Unset
        if isinstance(self.stand_by_hours, Unset):
            stand_by_hours = UNSET
        else:
            stand_by_hours = self.stand_by_hours

        reefer_hours: None | str | Unset
        if isinstance(self.reefer_hours, Unset):
            reefer_hours = UNSET
        else:
            reefer_hours = self.reefer_hours

        apu_hours: None | str | Unset
        if isinstance(self.apu_hours, Unset):
            apu_hours = UNSET
        else:
            apu_hours = self.apu_hours

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if telematic_partner is not UNSET:
            field_dict["TelematicPartner"] = telematic_partner
        if telematic_partner_id is not UNSET:
            field_dict["TelematicPartnerID"] = telematic_partner_id
        if transaction_id is not UNSET:
            field_dict["TransactionID"] = transaction_id
        if device_number is not UNSET:
            field_dict["DeviceNumber"] = device_number
        if transmission_date is not UNSET:
            field_dict["TransmissionDate"] = transmission_date
        if vin is not UNSET:
            field_dict["Vin"] = vin
        if vehicle_id is not UNSET:
            field_dict["VehicleID"] = vehicle_id
        if vehicle_name is not UNSET:
            field_dict["VehicleName"] = vehicle_name
        if vehicle_latitude is not UNSET:
            field_dict["VehicleLatitude"] = vehicle_latitude
        if vehicle_longitude is not UNSET:
            field_dict["VehicleLongitude"] = vehicle_longitude
        if company_name is not UNSET:
            field_dict["CompanyName"] = company_name
        if company_id is not UNSET:
            field_dict["CompanyID"] = company_id
        if status_code is not UNSET:
            field_dict["StatusCode"] = status_code
        if status_description is not UNSET:
            field_dict["StatusDescription"] = status_description
        if engine_odometer_miles is not UNSET:
            field_dict["EngineOdometerMiles"] = engine_odometer_miles
        if engine_odometer_kilometers is not UNSET:
            field_dict["EngineOdometerKilometers"] = engine_odometer_kilometers
        if engine_hours is not UNSET:
            field_dict["EngineHours"] = engine_hours
        if fuel_used is not UNSET:
            field_dict["FuelUsed"] = fuel_used
        if power_take_off_hours is not UNSET:
            field_dict["PowerTakeOffHours"] = power_take_off_hours
        if stand_by_hours is not UNSET:
            field_dict["StandByHours"] = stand_by_hours
        if reefer_hours is not UNSET:
            field_dict["ReeferHours"] = reefer_hours
        if apu_hours is not UNSET:
            field_dict["APUHours"] = apu_hours

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _telematic_partner = d.pop("TelematicPartner", UNSET)
        telematic_partner: TelematicPartner | Unset
        if isinstance(_telematic_partner, Unset):
            telematic_partner = UNSET
        else:
            telematic_partner = TelematicPartner(_telematic_partner)

        telematic_partner_id = d.pop("TelematicPartnerID", UNSET)

        def _parse_transaction_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transaction_id = _parse_transaction_id(d.pop("TransactionID", UNSET))

        def _parse_device_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_number = _parse_device_number(d.pop("DeviceNumber", UNSET))

        def _parse_transmission_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transmission_date = _parse_transmission_date(d.pop("TransmissionDate", UNSET))

        def _parse_vin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vin = _parse_vin(d.pop("Vin", UNSET))

        def _parse_vehicle_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_id = _parse_vehicle_id(d.pop("VehicleID", UNSET))

        def _parse_vehicle_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_name = _parse_vehicle_name(d.pop("VehicleName", UNSET))

        def _parse_vehicle_latitude(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_latitude = _parse_vehicle_latitude(d.pop("VehicleLatitude", UNSET))

        def _parse_vehicle_longitude(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle_longitude = _parse_vehicle_longitude(d.pop("VehicleLongitude", UNSET))

        def _parse_company_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_name = _parse_company_name(d.pop("CompanyName", UNSET))

        def _parse_company_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_id = _parse_company_id(d.pop("CompanyID", UNSET))

        def _parse_status_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_code = _parse_status_code(d.pop("StatusCode", UNSET))

        def _parse_status_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_description = _parse_status_description(d.pop("StatusDescription", UNSET))

        def _parse_engine_odometer_miles(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_odometer_miles = _parse_engine_odometer_miles(d.pop("EngineOdometerMiles", UNSET))

        def _parse_engine_odometer_kilometers(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_odometer_kilometers = _parse_engine_odometer_kilometers(d.pop("EngineOdometerKilometers", UNSET))

        def _parse_engine_hours(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        engine_hours = _parse_engine_hours(d.pop("EngineHours", UNSET))

        def _parse_fuel_used(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fuel_used = _parse_fuel_used(d.pop("FuelUsed", UNSET))

        def _parse_power_take_off_hours(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        power_take_off_hours = _parse_power_take_off_hours(d.pop("PowerTakeOffHours", UNSET))

        def _parse_stand_by_hours(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stand_by_hours = _parse_stand_by_hours(d.pop("StandByHours", UNSET))

        def _parse_reefer_hours(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reefer_hours = _parse_reefer_hours(d.pop("ReeferHours", UNSET))

        def _parse_apu_hours(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        apu_hours = _parse_apu_hours(d.pop("APUHours", UNSET))

        telematic = cls(
            telematic_partner=telematic_partner,
            telematic_partner_id=telematic_partner_id,
            transaction_id=transaction_id,
            device_number=device_number,
            transmission_date=transmission_date,
            vin=vin,
            vehicle_id=vehicle_id,
            vehicle_name=vehicle_name,
            vehicle_latitude=vehicle_latitude,
            vehicle_longitude=vehicle_longitude,
            company_name=company_name,
            company_id=company_id,
            status_code=status_code,
            status_description=status_description,
            engine_odometer_miles=engine_odometer_miles,
            engine_odometer_kilometers=engine_odometer_kilometers,
            engine_hours=engine_hours,
            fuel_used=fuel_used,
            power_take_off_hours=power_take_off_hours,
            stand_by_hours=stand_by_hours,
            reefer_hours=reefer_hours,
            apu_hours=apu_hours,
        )

        return telematic

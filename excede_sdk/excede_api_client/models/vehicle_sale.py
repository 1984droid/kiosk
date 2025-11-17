from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vhsls import VHSLS
    from ..models.vhslscon import VHSLSCON
    from ..models.vhslsequ import VHSLSEQU
    from ..models.vhslsfin import VHSLSFIN
    from ..models.vhslsins import VHSLSINS
    from ..models.vhslsipo import VHSLSIPO
    from ..models.vhslslse import VHSLSLSE


T = TypeVar("T", bound="VehicleSale")


@_attrs_define
class VehicleSale:
    header: VHSLS | Unset = UNSET
    financial: VHSLSFIN | Unset = UNSET
    lease: VHSLSLSE | Unset = UNSET
    add_on_front_end: list[VHSLSEQU] | None | Unset = UNSET
    add_on_back_end_product: list[VHSLSIPO] | None | Unset = UNSET
    add_on_back_end_service: list[VHSLSCON] | None | Unset = UNSET
    insurance: list[VHSLSINS] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        header: dict[str, Any] | Unset = UNSET
        if not isinstance(self.header, Unset):
            header = self.header.to_dict()

        financial: dict[str, Any] | Unset = UNSET
        if not isinstance(self.financial, Unset):
            financial = self.financial.to_dict()

        lease: dict[str, Any] | Unset = UNSET
        if not isinstance(self.lease, Unset):
            lease = self.lease.to_dict()

        add_on_front_end: list[dict[str, Any]] | None | Unset
        if isinstance(self.add_on_front_end, Unset):
            add_on_front_end = UNSET
        elif isinstance(self.add_on_front_end, list):
            add_on_front_end = []
            for add_on_front_end_type_0_item_data in self.add_on_front_end:
                add_on_front_end_type_0_item = add_on_front_end_type_0_item_data.to_dict()
                add_on_front_end.append(add_on_front_end_type_0_item)

        else:
            add_on_front_end = self.add_on_front_end

        add_on_back_end_product: list[dict[str, Any]] | None | Unset
        if isinstance(self.add_on_back_end_product, Unset):
            add_on_back_end_product = UNSET
        elif isinstance(self.add_on_back_end_product, list):
            add_on_back_end_product = []
            for add_on_back_end_product_type_0_item_data in self.add_on_back_end_product:
                add_on_back_end_product_type_0_item = add_on_back_end_product_type_0_item_data.to_dict()
                add_on_back_end_product.append(add_on_back_end_product_type_0_item)

        else:
            add_on_back_end_product = self.add_on_back_end_product

        add_on_back_end_service: list[dict[str, Any]] | None | Unset
        if isinstance(self.add_on_back_end_service, Unset):
            add_on_back_end_service = UNSET
        elif isinstance(self.add_on_back_end_service, list):
            add_on_back_end_service = []
            for add_on_back_end_service_type_0_item_data in self.add_on_back_end_service:
                add_on_back_end_service_type_0_item = add_on_back_end_service_type_0_item_data.to_dict()
                add_on_back_end_service.append(add_on_back_end_service_type_0_item)

        else:
            add_on_back_end_service = self.add_on_back_end_service

        insurance: list[dict[str, Any]] | None | Unset
        if isinstance(self.insurance, Unset):
            insurance = UNSET
        elif isinstance(self.insurance, list):
            insurance = []
            for insurance_type_0_item_data in self.insurance:
                insurance_type_0_item = insurance_type_0_item_data.to_dict()
                insurance.append(insurance_type_0_item)

        else:
            insurance = self.insurance

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if header is not UNSET:
            field_dict["Header"] = header
        if financial is not UNSET:
            field_dict["Financial"] = financial
        if lease is not UNSET:
            field_dict["Lease"] = lease
        if add_on_front_end is not UNSET:
            field_dict["AddOnFrontEnd"] = add_on_front_end
        if add_on_back_end_product is not UNSET:
            field_dict["AddOnBackEndProduct"] = add_on_back_end_product
        if add_on_back_end_service is not UNSET:
            field_dict["AddOnBackEndService"] = add_on_back_end_service
        if insurance is not UNSET:
            field_dict["Insurance"] = insurance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vhsls import VHSLS
        from ..models.vhslscon import VHSLSCON
        from ..models.vhslsequ import VHSLSEQU
        from ..models.vhslsfin import VHSLSFIN
        from ..models.vhslsins import VHSLSINS
        from ..models.vhslsipo import VHSLSIPO
        from ..models.vhslslse import VHSLSLSE

        d = dict(src_dict)
        _header = d.pop("Header", UNSET)
        header: VHSLS | Unset
        if isinstance(_header, Unset):
            header = UNSET
        else:
            header = VHSLS.from_dict(_header)

        _financial = d.pop("Financial", UNSET)
        financial: VHSLSFIN | Unset
        if isinstance(_financial, Unset):
            financial = UNSET
        else:
            financial = VHSLSFIN.from_dict(_financial)

        _lease = d.pop("Lease", UNSET)
        lease: VHSLSLSE | Unset
        if isinstance(_lease, Unset):
            lease = UNSET
        else:
            lease = VHSLSLSE.from_dict(_lease)

        def _parse_add_on_front_end(data: object) -> list[VHSLSEQU] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                add_on_front_end_type_0 = []
                _add_on_front_end_type_0 = data
                for add_on_front_end_type_0_item_data in _add_on_front_end_type_0:
                    add_on_front_end_type_0_item = VHSLSEQU.from_dict(add_on_front_end_type_0_item_data)

                    add_on_front_end_type_0.append(add_on_front_end_type_0_item)

                return add_on_front_end_type_0
            except:  # noqa: E722
                pass
            return cast(list[VHSLSEQU] | None | Unset, data)

        add_on_front_end = _parse_add_on_front_end(d.pop("AddOnFrontEnd", UNSET))

        def _parse_add_on_back_end_product(data: object) -> list[VHSLSIPO] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                add_on_back_end_product_type_0 = []
                _add_on_back_end_product_type_0 = data
                for add_on_back_end_product_type_0_item_data in _add_on_back_end_product_type_0:
                    add_on_back_end_product_type_0_item = VHSLSIPO.from_dict(add_on_back_end_product_type_0_item_data)

                    add_on_back_end_product_type_0.append(add_on_back_end_product_type_0_item)

                return add_on_back_end_product_type_0
            except:  # noqa: E722
                pass
            return cast(list[VHSLSIPO] | None | Unset, data)

        add_on_back_end_product = _parse_add_on_back_end_product(d.pop("AddOnBackEndProduct", UNSET))

        def _parse_add_on_back_end_service(data: object) -> list[VHSLSCON] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                add_on_back_end_service_type_0 = []
                _add_on_back_end_service_type_0 = data
                for add_on_back_end_service_type_0_item_data in _add_on_back_end_service_type_0:
                    add_on_back_end_service_type_0_item = VHSLSCON.from_dict(add_on_back_end_service_type_0_item_data)

                    add_on_back_end_service_type_0.append(add_on_back_end_service_type_0_item)

                return add_on_back_end_service_type_0
            except:  # noqa: E722
                pass
            return cast(list[VHSLSCON] | None | Unset, data)

        add_on_back_end_service = _parse_add_on_back_end_service(d.pop("AddOnBackEndService", UNSET))

        def _parse_insurance(data: object) -> list[VHSLSINS] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                insurance_type_0 = []
                _insurance_type_0 = data
                for insurance_type_0_item_data in _insurance_type_0:
                    insurance_type_0_item = VHSLSINS.from_dict(insurance_type_0_item_data)

                    insurance_type_0.append(insurance_type_0_item)

                return insurance_type_0
            except:  # noqa: E722
                pass
            return cast(list[VHSLSINS] | None | Unset, data)

        insurance = _parse_insurance(d.pop("Insurance", UNSET))

        vehicle_sale = cls(
            header=header,
            financial=financial,
            lease=lease,
            add_on_front_end=add_on_front_end,
            add_on_back_end_product=add_on_back_end_product,
            add_on_back_end_service=add_on_back_end_service,
            insurance=insurance,
        )

        return vehicle_sale

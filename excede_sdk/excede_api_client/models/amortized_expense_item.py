from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.acmca import ACMCA
    from ..models.acrcr import ACRCR
    from ..models.psamacrcritm import PSAMACRCRITM


T = TypeVar("T", bound="AmortizedExpenseItem")


@_attrs_define
class AmortizedExpenseItem:
    id: int | Unset = UNSET
    rcr_id: None | str | Unset = UNSET
    mca_id: None | str | Unset = UNSET
    amt_db: float | Unset = UNSET
    amt_cr: float | Unset = UNSET
    ctrl: None | str | Unset = UNSET
    xref: None | str | Unset = UNSET
    ts: None | str | Unset = UNSET
    mca: ACMCA | Unset = UNSET
    rcr: ACRCR | Unset = UNSET
    unit_amortization_settings: PSAMACRCRITM | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        rcr_id: None | str | Unset
        if isinstance(self.rcr_id, Unset):
            rcr_id = UNSET
        else:
            rcr_id = self.rcr_id

        mca_id: None | str | Unset
        if isinstance(self.mca_id, Unset):
            mca_id = UNSET
        else:
            mca_id = self.mca_id

        amt_db = self.amt_db

        amt_cr = self.amt_cr

        ctrl: None | str | Unset
        if isinstance(self.ctrl, Unset):
            ctrl = UNSET
        else:
            ctrl = self.ctrl

        xref: None | str | Unset
        if isinstance(self.xref, Unset):
            xref = UNSET
        else:
            xref = self.xref

        ts: None | str | Unset
        if isinstance(self.ts, Unset):
            ts = UNSET
        else:
            ts = self.ts

        mca: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mca, Unset):
            mca = self.mca.to_dict()

        rcr: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rcr, Unset):
            rcr = self.rcr.to_dict()

        unit_amortization_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.unit_amortization_settings, Unset):
            unit_amortization_settings = self.unit_amortization_settings.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if rcr_id is not UNSET:
            field_dict["RcrId"] = rcr_id
        if mca_id is not UNSET:
            field_dict["McaId"] = mca_id
        if amt_db is not UNSET:
            field_dict["AmtDb"] = amt_db
        if amt_cr is not UNSET:
            field_dict["AmtCr"] = amt_cr
        if ctrl is not UNSET:
            field_dict["Ctrl"] = ctrl
        if xref is not UNSET:
            field_dict["Xref"] = xref
        if ts is not UNSET:
            field_dict["TS"] = ts
        if mca is not UNSET:
            field_dict["Mca"] = mca
        if rcr is not UNSET:
            field_dict["Rcr"] = rcr
        if unit_amortization_settings is not UNSET:
            field_dict["UnitAmortizationSettings"] = unit_amortization_settings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.acmca import ACMCA
        from ..models.acrcr import ACRCR
        from ..models.psamacrcritm import PSAMACRCRITM

        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        def _parse_rcr_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rcr_id = _parse_rcr_id(d.pop("RcrId", UNSET))

        def _parse_mca_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mca_id = _parse_mca_id(d.pop("McaId", UNSET))

        amt_db = d.pop("AmtDb", UNSET)

        amt_cr = d.pop("AmtCr", UNSET)

        def _parse_ctrl(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ctrl = _parse_ctrl(d.pop("Ctrl", UNSET))

        def _parse_xref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        xref = _parse_xref(d.pop("Xref", UNSET))

        def _parse_ts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ts = _parse_ts(d.pop("TS", UNSET))

        _mca = d.pop("Mca", UNSET)
        mca: ACMCA | Unset
        if isinstance(_mca, Unset):
            mca = UNSET
        else:
            mca = ACMCA.from_dict(_mca)

        _rcr = d.pop("Rcr", UNSET)
        rcr: ACRCR | Unset
        if isinstance(_rcr, Unset):
            rcr = UNSET
        else:
            rcr = ACRCR.from_dict(_rcr)

        _unit_amortization_settings = d.pop("UnitAmortizationSettings", UNSET)
        unit_amortization_settings: PSAMACRCRITM | Unset
        if isinstance(_unit_amortization_settings, Unset):
            unit_amortization_settings = UNSET
        else:
            unit_amortization_settings = PSAMACRCRITM.from_dict(_unit_amortization_settings)

        amortized_expense_item = cls(
            id=id,
            rcr_id=rcr_id,
            mca_id=mca_id,
            amt_db=amt_db,
            amt_cr=amt_cr,
            ctrl=ctrl,
            xref=xref,
            ts=ts,
            mca=mca,
            rcr=rcr,
            unit_amortization_settings=unit_amortization_settings,
        )

        return amortized_expense_item

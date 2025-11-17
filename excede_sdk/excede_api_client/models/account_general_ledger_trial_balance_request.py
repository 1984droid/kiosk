from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

T = TypeVar("T", bound="AccountGeneralLedgerTrialBalanceRequest")


@_attrs_define
class AccountGeneralLedgerTrialBalanceRequest:
    corp_id: str
    brn_id: str
    mca_id: str
    class_: str
    date_end: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        corp_id = self.corp_id

        brn_id = self.brn_id

        mca_id = self.mca_id

        class_ = self.class_

        date_end = self.date_end.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "CorpId": corp_id,
                "BrnId": brn_id,
                "McaId": mca_id,
                "Class": class_,
                "DateEnd": date_end,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        corp_id = d.pop("CorpId")

        brn_id = d.pop("BrnId")

        mca_id = d.pop("McaId")

        class_ = d.pop("Class")

        date_end = isoparse(d.pop("DateEnd"))

        account_general_ledger_trial_balance_request = cls(
            corp_id=corp_id,
            brn_id=brn_id,
            mca_id=mca_id,
            class_=class_,
            date_end=date_end,
        )

        return account_general_ledger_trial_balance_request

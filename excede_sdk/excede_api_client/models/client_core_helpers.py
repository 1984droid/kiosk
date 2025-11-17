
"""
Excede Client – Core helpers (full)
----------------------------------
Strongly-typed helpers using only your excede_api_client modules.

- get_part_core(prt_id)                     -> PTCOR
- search_part_core(criteria)                -> PTCORDbSearchResult
- get_customer_core(itm_id)                 -> PTCORCUS
- search_customer_core(criteria)            -> PTCORCUSDbSearchResult
- get_vendor_core(itm_id)                   -> PTCORVEN
- search_vendor_core(criteria)              -> PTCORVENDbSearchResult
"""
from typing import Optional

from excede_sdk.client import ExcedeSDK

# Models
from excede_sdk.excede_api_client.models.ptcor import PTCOR
from excede_sdk.excede_api_client.models.ptcor_db_search_result import PTCORDbSearchResult
from excede_sdk.excede_api_client.models.ptcorcus import PTCORCUS
from excede_sdk.excede_api_client.models.ptcorcus_db_search_result import PTCORCUSDbSearchResult
from excede_sdk.excede_api_client.models.ptcorven import PTCORVEN
from excede_sdk.excede_api_client.models.ptcorven_db_search_result import PTCORVENDbSearchResult
from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

class CoreHelpers:
    def __init__(self, sdk: ExcedeSDK) -> None:
        self._sdk = sdk

    # ---------- On-hand Core (PTCOR) ----------
    def get_part_core(self, prt_id: str) -> Optional[PTCOR]:
        return self._sdk.dispatch(
            "Excede-Backend.excede_api_client.api.part_core.get_api_part_core_prt_id",
            prt_id=str(prt_id),
        )

    def search_part_core(self, criteria: DbSearchCriteria) -> Optional[PTCORDbSearchResult]:
        return self._sdk.dispatch(
            "Excede-Backend.excede_api_client.api.part_core.post_api_search_part_core",
            body=criteria,
        )

    # ---------- Customer Core (PTCORCUS) ----------
    def get_customer_core(self, itm_id: int) -> Optional[PTCORCUS]:
        return self._sdk.dispatch(
            "Excede-Backend.excede_api_client.api.part_customer_core.get_api_part_customer_core_itm_id",
            itm_id=int(itm_id),
        )

    def search_customer_core(self, criteria: DbSearchCriteria) -> Optional[PTCORCUSDbSearchResult]:
        return self._sdk.dispatch(
            "Excede-Backend.excede_api_client.api.part_customer_core.post_api_search_part_customer_core",
            body=criteria,
        )

    # ---------- Vendor Core (PTCORVEN) ----------
    def get_vendor_core(self, itm_id: int) -> Optional[PTCORVEN]:
        return self._sdk.dispatch(
            "Excede-Backend.excede_api_client.api.part_vendor_core.get_api_part_vendor_core_itm_id",
            itm_id=int(itm_id),
        )

    def search_vendor_core(self, criteria: DbSearchCriteria) -> Optional[PTCORVENDbSearchResult]:
        return self._sdk.dispatch(
            "Excede-Backend.excede_api_client.api.part_vendor_core.post_api_search_part_vendor_core",
            body=criteria,
        )

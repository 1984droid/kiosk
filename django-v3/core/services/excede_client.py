"""
Excede API client wrapper for Django v3
Reuses the existing excede_sdk from parent project
"""

import logging
import sys
from pathlib import Path
from typing import Any, List, Optional

# Add parent directory to sys.path to import excede_sdk
parent_dir = Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(parent_dir))

from excede_sdk.client import ExcedeClient
from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria
from excede_sdk.excede_api_client.models.svsls import SVSLS
from excede_sdk.excede_api_client.models.svsls_db_search_result import SVSLSDbSearchResult
from excede_sdk.excede_api_client.models.svslsops import SVSLSOPS
from excede_sdk.excede_api_client.models.svslsops_db_search_result import SVSLSOPSDbSearchResult
from excede_sdk.excede_api_client.models.svslsitm import SVSLSITM
from excede_sdk.excede_api_client.models.svslsitm_db_search_result import SVSLSITMDbSearchResult
from excede_sdk.excede_api_client.models.cobrn import COBRN
from excede_sdk.excede_api_client.models.cobrn_db_search_result import COBRNDbSearchResult
from excede_sdk.excede_api_client.models.coemp import COEMP
from excede_sdk.excede_api_client.models.coemp_db_search_result import COEMPDbSearchResult
from excede_sdk.excede_api_client.models.coemplbr import COEMPLBR
from excede_sdk.excede_api_client.models.coemplbr_db_search_result import COEMPLBRDbSearchResult
from excede_sdk.excede_api_client.models.cocus import COCUS
from excede_sdk.excede_api_client.models.cocus_db_search_result import COCUSDbSearchResult
from excede_sdk.excede_api_client.models.ptsls import PTSLS
from excede_sdk.excede_api_client.models.ptsls_db_search_result import PTSLSDbSearchResult
from excede_sdk.excede_api_client.models.ptslsitm import PTSLSITM
from excede_sdk.excede_api_client.models.ptslsitm_db_search_result import PTSLSITMDbSearchResult
from excede_sdk.excede_api_client.models.pttrf import PTTRF
from excede_sdk.excede_api_client.models.pttrf_db_search_result import PTTRFDbSearchResult
from excede_sdk.excede_api_client.models.pttrfitm import PTTRFITM
from excede_sdk.excede_api_client.models.pttrfitm_db_search_result import PTTRFITMDbSearchResult
from excede_sdk.excede_api_client.types import UNSET, Unset

logger = logging.getLogger(__name__)


class ExcedeAPIClient:
    """
    Django wrapper for Excede SDK
    Provides clean interface to fetch data from Excede API
    """

    def __init__(self, client: ExcedeClient):
        self._client = client

    @staticmethod
    def _coerce_value(value: Any) -> Any:
        """Convert UNSET/Unset to None"""
        if value is None or isinstance(value, Unset) or value is UNSET:
            return None
        return value

    # Model mapping for dict parsing
    _MODEL_MAP = {
        "SVSLSDbSearchResult": SVSLS,
        "SVSLSOPSDbSearchResult": SVSLSOPS,
        "SVSLSITMDbSearchResult": SVSLSITM,
        "COBRNDbSearchResult": COBRN,
        "COEMPDbSearchResult": COEMP,
        "COEMPLBRDbSearchResult": COEMPLBR,
        "COCUSDbSearchResult": COCUS,
        "PTSLSDbSearchResult": PTSLS,
        "PTSLSITMDbSearchResult": PTSLSITM,
        "PTTRFDbSearchResult": PTTRF,
        "PTTRFITMDbSearchResult": PTTRFITM,
    }

    def _search(
        self,
        endpoint: str,
        result_type: type,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> List[Any]:
        """Generic search helper"""
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }

        criteria = DbSearchCriteria(**criteria_kwargs)
        result = self._client.dispatch(endpoint, body=criteria)

        if isinstance(result, result_type):
            items = result.items
            if isinstance(items, Unset) or items is None:
                return []
            return list(items)

        # Handle dict responses - parse items directly from list
        if isinstance(result, dict):
            # Try both "Items" (capital) and "items" (lowercase)
            raw_items = result.get("Items") or result.get("items") or []

            if not isinstance(raw_items, list):
                logger.warning(f"Items field is not a list: {type(raw_items)}")
                return []

            if not raw_items:
                logger.debug(f"No items in result (empty list)")
                return []

            # Get the item model class
            item_model = self._MODEL_MAP.get(result_type.__name__)
            if not item_model:
                logger.error(f"No model mapping for {result_type.__name__}")
                return []

            rows = []
            for obj in raw_items:
                if isinstance(obj, dict):
                    try:
                        rows.append(item_model.from_dict(obj))
                    except Exception as e:
                        logger.error(f"Failed to parse item: {e}")
                else:
                    # Already a model instance
                    rows.append(obj)

            logger.info(f"Successfully parsed {len(rows)} items from dict")
            return rows

        logger.warning(f"Unexpected result type from {endpoint}: {type(result)}")
        return []

    # ========================================================================
    # MASTER DATA
    # ========================================================================

    def search_branches(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[COBRN]:
        """Search branches (COBRN)"""
        return self._search(
            "excede_sdk.excede_api_client.api.branch.post_api_search_branch",
            COBRNDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

    def search_employees(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[COEMP]:
        """Search employees (COEMP)"""
        return self._search(
            "excede_sdk.excede_api_client.api.employee.post_api_search_employee",
            COEMPDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

    def search_employee_punches(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> List[COEMPLBR]:
        """Search employee punches/time entries (COEMPLBR)"""
        return self._search(
            "excede_sdk.excede_api_client.api.employee_punch.post_api_search_employee_punch",
            COEMPLBRDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
            skip=skip,
        )

    def search_customers(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[COCUS]:
        """Search customers (COCUS)"""
        return self._search(
            "excede_sdk.excede_api_client.api.customer.post_api_search_customer",
            COCUSDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

    # ========================================================================
    # SERVICE OPERATIONS
    # ========================================================================

    def search_service_orders(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[SVSLS]:
        """Search service orders (SVSLS)"""
        return self._search(
            "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
            SVSLSDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

    def search_service_order_operations(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[SVSLSOPS]:
        """Search service order operations (SVSLSOPS)"""
        return self._search(
            "excede_sdk.excede_api_client.api.service_order_operation.post_api_search_service_order_operation",
            SVSLSOPSDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

    def search_service_order_items(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[SVSLSITM]:
        """Search service order items (SVSLSITM)"""
        return self._search(
            "excede_sdk.excede_api_client.api.service_order_operation_item.post_api_search_service_order_operation_item",
            SVSLSITMDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

    # ========================================================================
    # PARTS SALES (Branch 180)
    # ========================================================================

    def search_parts_orders(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[PTSLS]:
        """Search parts orders (PTSLS)"""
        return self._search(
            "excede_sdk.excede_api_client.api.part_order.post_api_search_part_order",
            PTSLSDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

    def search_parts_order_items(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[PTSLSITM]:
        """Search parts order items (PTSLSITM)"""
        return self._search(
            "excede_sdk.excede_api_client.api.part_order_item.post_api_search_part_order_item",
            PTSLSITMDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

    # ========================================================================
    # PARTS TRANSFERS (Branch 180 support)
    # ========================================================================

    def search_parts_transfers(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[PTTRF]:
        """Search parts transfers (PTTRF)"""
        return self._search(
            "excede_sdk.excede_api_client.api.part_transfer.post_api_search_part_transfer",
            PTTRFDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

    def search_parts_transfer_items(
        self,
        where: str = "",
        order_by: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[PTTRFITM]:
        """Search parts transfer items (PTTRFITM)"""
        return self._search(
            "excede_sdk.excede_api_client.api.part_transfer_item.post_api_search_part_transfer_item",
            PTTRFITMDbSearchResult,
            where=where,
            order_by=order_by,
            limit=limit,
        )

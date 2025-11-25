# app/services/part_management_service.py
"""
Service for managing parts: search, promote from tape, etc.
"""
from __future__ import annotations

import logging
from typing import List, Any

from excede_sdk.client import ExcedeClient
from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria
from excede_sdk.excede_api_client.types import UNSET

from app.schemas.part_managed import (
    ManagedPart,
    PartTape,
    PTPRTItemListResponse,
    PromotePartsResponse,
)

logger = logging.getLogger(__name__)


class PartManagementService:
    """Service for interacting with Excede parts management APIs."""

    def __init__(self, excede_client: ExcedeClient) -> None:
        self._client = excede_client

    def search_managed_parts(
        self,
        where: str = "",
        order_by: str | None = None,
        limit: int | None = 100,
        skip: int | None = None,
        includes: list[str] | None = None,
    ) -> List[ManagedPart]:
        """
        Search managed parts (PTPRT).

        Args:
            where: Dynamic LINQ filter expression (e.g., 'PrtId eq "ABC123"')
            order_by: Sort expression
            limit: Max results per page
            skip: Skip results
            includes: Navigation properties to include

        Returns:
            List of ManagedPart DTOs
        """
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }
        if includes:
            criteria_kwargs["includes"] = includes

        criteria = DbSearchCriteria(**criteria_kwargs)

        logger.debug(f"Searching managed parts with WHERE: {where[:500]}")

        try:
            result = self._client.dispatch(
                "excede_sdk.excede_api_client.api.part_managed.post_api_search_part_managed",
                body=criteria,
            )
        except Exception as e:
            logger.error(f"Managed parts search EXCEPTION. WHERE: {where[:200]}, Error: {e}")
            return []

        if result is None:
            logger.error(f"Managed parts search returned None. WHERE: {where[:200]}")
            return []

        # Parse response - could be typed object or dict
        parts: List[ManagedPart] = []

        if isinstance(result, dict):
            raw_items = result.get("Items") or result.get("items") or []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, dict):
                        parts.append(ManagedPart(**obj))
                    else:
                        parts.append(obj)
        elif hasattr(result, "items"):
            items = getattr(result, "items")
            if items and not isinstance(items, type(UNSET)):
                parts = [ManagedPart(**item) if isinstance(item, dict) else item for item in items]

        logger.info(f"Found {len(parts)} managed parts")
        return parts

    def search_tape_parts(
        self,
        where: str = "",
        order_by: str | None = None,
        limit: int | None = 100,
        skip: int | None = None,
    ) -> List[PartTape]:
        """
        Search vendor tape parts (PTTAP).

        Args:
            where: Dynamic LINQ filter expression
            order_by: Sort expression
            limit: Max results per page
            skip: Skip results

        Returns:
            List of PartTape DTOs
        """
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }

        criteria = DbSearchCriteria(**criteria_kwargs)

        logger.debug(f"Searching tape parts with WHERE: {where[:500]}")

        try:
            result = self._client.dispatch(
                "excede_sdk.excede_api_client.api.part_tape.post_api_search_part_tape",
                body=criteria,
            )
        except Exception as e:
            logger.error(f"Tape parts search EXCEPTION. WHERE: {where[:200]}, Error: {e}")
            return []

        if result is None:
            logger.error(f"Tape parts search returned None. WHERE: {where[:200]}")
            return []

        # Parse response
        parts: List[PartTape] = []

        if isinstance(result, dict):
            raw_items = result.get("Items") or result.get("items") or []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, dict):
                        parts.append(PartTape(**obj))
                    else:
                        parts.append(obj)
        elif hasattr(result, "items"):
            items = getattr(result, "items")
            if items and not isinstance(items, type(UNSET)):
                parts = [PartTape(**item) if isinstance(item, dict) else item for item in items]

        logger.info(f"Found {len(parts)} tape parts")
        return parts

    def promote_parts_from_tape(self, part_ids: List[str]) -> PromotePartsResponse:
        """
        Promote parts from vendor tape to managed inventory.

        Args:
            part_ids: List of managed part IDs to promote

        Returns:
            PromotePartsResponse with results and counts
        """
        if not part_ids:
            logger.warning("Attempted to promote empty list of parts")
            return PromotePartsResponse(
                results=[],
                success_count=0,
                error_count=0
            )

        logger.info(f"Promoting {len(part_ids)} parts from tape: {part_ids}")

        try:
            result = self._client.dispatch(
                "excede_sdk.excede_api_client.api.part_managed.post_api_part_managed_promote_from_tape",
                body=part_ids,
            )
        except Exception as e:
            logger.error(f"Part promotion EXCEPTION. Error: {e}")
            return PromotePartsResponse(
                results=[],
                success_count=0,
                error_count=len(part_ids)
            )

        # Parse response - should be List[PTPRTItemListResponse]
        results: List[PTPRTItemListResponse] = []
        success_count = 0
        error_count = 0

        if isinstance(result, list):
            for item in result:
                if isinstance(item, dict):
                    response_item = PTPRTItemListResponse(**item)
                else:
                    response_item = item

                results.append(response_item)

                # Check if successful (ResponseCode 0 or Item present)
                if (response_item.ResponseCode == 0 or
                    response_item.ResponseCode is None or
                    response_item.Item is not None):
                    success_count += 1
                else:
                    error_count += 1
        elif result is not None:
            # Single item or unexpected format
            logger.warning(f"Unexpected promote response format: {type(result)}")
            if isinstance(result, dict):
                response_item = PTPRTItemListResponse(**result)
                results.append(response_item)
                if response_item.ResponseCode == 0 or response_item.Item is not None:
                    success_count = 1
                else:
                    error_count = 1

        logger.info(f"Part promotion completed: {success_count} succeeded, {error_count} failed")

        return PromotePartsResponse(
            results=results,
            success_count=success_count,
            error_count=error_count
        )

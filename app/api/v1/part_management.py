# app/api/v1/part_management.py
"""
API endpoints for part management operations.
Handles managed parts, tape parts, and promotion operations.
"""
from __future__ import annotations

import logging
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query

from app.deps import get_part_management_service
from app.schemas.part_managed import (
    ManagedPart,
    PartTape,
    PartManagedSearchRequest,
    PartManagedSearchResponse,
    PartTapeSearchRequest,
    PartTapeSearchResult,
    PromotePartsRequest,
    PromotePartsResponse,
)
from app.services.part_management_service import PartManagementService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/parts", tags=["Parts Management"])


@router.post("/search/managed", response_model=PartManagedSearchResponse)
async def search_managed_parts(
    request: PartManagedSearchRequest,
    service: PartManagementService = Depends(get_part_management_service),
) -> PartManagedSearchResponse:
    """
    Search managed parts (PTPRT) using Dynamic LINQ filters.

    Example request:
    ```json
    {
        "Where": "BrnId eq \\"101\\" and QtyOnHand gt 0",
        "OrderBy": "PrtId",
        "Limit": 100,
        "Skip": 0
    }
    ```
    """
    try:
        parts = service.search_managed_parts(
            where=request.Where,
            order_by=request.OrderBy or None,
            limit=request.Limit,
            skip=request.Skip,
            includes=request.Includes if request.Includes else None,
        )

        return PartManagedSearchResponse(
            TotalItems=len(parts),  # Note: This is current page count, not total
            Items=parts,
            Limit=request.Limit,
            Skip=request.Skip,
        )
    except Exception as e:
        logger.error(f"Failed to search managed parts: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to search managed parts: {str(e)}")


@router.post("/search/tape", response_model=PartTapeSearchResult)
async def search_tape_parts(
    request: PartTapeSearchRequest,
    service: PartManagementService = Depends(get_part_management_service),
) -> PartTapeSearchResult:
    """
    Search vendor tape parts (PTTAP) using Dynamic LINQ filters.

    Example request:
    ```json
    {
        "Where": "SrcId eq \\"VENDOR1\\"",
        "OrderBy": "VenPrtId",
        "Limit": 100,
        "Skip": 0
    }
    ```
    """
    try:
        parts = service.search_tape_parts(
            where=request.Where,
            order_by=request.OrderBy or None,
            limit=request.Limit,
            skip=request.Skip,
        )

        return PartTapeSearchResult(
            TotalItems=len(parts),
            Items=parts,
            Limit=request.Limit,
            Skip=request.Skip,
        )
    except Exception as e:
        logger.error(f"Failed to search tape parts: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to search tape parts: {str(e)}")


@router.post("/promote", response_model=PromotePartsResponse)
async def promote_parts_from_tape(
    request: PromotePartsRequest,
    service: PartManagementService = Depends(get_part_management_service),
) -> PromotePartsResponse:
    """
    Promote parts from vendor tape to managed inventory.

    This operation takes a list of managed part IDs and promotes them
    from the vendor tape (PTTAP) to managed parts (PTPRT).

    Example request:
    ```json
    {
        "part_ids": ["PART001", "PART002", "PART003"]
    }
    ```

    Returns details for each part including success/failure status.
    """
    if not request.part_ids:
        raise HTTPException(status_code=400, detail="part_ids list cannot be empty")

    try:
        response = service.promote_parts_from_tape(request.part_ids)
        return response
    except Exception as e:
        logger.error(f"Failed to promote parts: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to promote parts: {str(e)}")


@router.get("/managed/{part_id}", response_model=ManagedPart | None)
async def get_managed_part(
    part_id: str,
    service: PartManagementService = Depends(get_part_management_service),
) -> ManagedPart | None:
    """
    Get a single managed part by ID.

    Args:
        part_id: The managed part ID (PrtId)

    Returns:
        ManagedPart or None if not found
    """
    try:
        parts = service.search_managed_parts(
            where=f'PrtId eq "{part_id}"',
            limit=1,
        )

        if not parts:
            raise HTTPException(status_code=404, detail=f"Part {part_id} not found")

        return parts[0]
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get managed part {part_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to get managed part: {str(e)}")


@router.get("/tape/{vendor_part_id}", response_model=PartTape | None)
async def get_tape_part(
    vendor_part_id: str,
    source_id: str = Query(..., description="Vendor source ID (SrcId)"),
    service: PartManagementService = Depends(get_part_management_service),
) -> PartTape | None:
    """
    Get a single vendor tape part by vendor part ID and source.

    Args:
        vendor_part_id: The vendor part ID (VenPrtId)
        source_id: The vendor source ID (SrcId)

    Returns:
        PartTape or None if not found
    """
    try:
        parts = service.search_tape_parts(
            where=f'VenPrtId eq "{vendor_part_id}" and SrcId eq "{source_id}"',
            limit=1,
        )

        if not parts:
            raise HTTPException(
                status_code=404,
                detail=f"Tape part {vendor_part_id} from {source_id} not found"
            )

        return parts[0]
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get tape part {vendor_part_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to get tape part: {str(e)}")

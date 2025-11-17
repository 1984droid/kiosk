from datetime import date
from typing import Any

from fastapi import APIRouter, Depends, Query, HTTPException

from app.core.security import get_api_key
from app.deps import (
    get_service_orders_service,
    get_excede_gateway,
)
from app.schemas.service_orders import (
    ServiceOrderSummary,
    ServiceOrderOperationSummary,
    ServiceOrderItemSummary,
    ServiceOrderDetail,
)
from app.services.service_orders_service import ServiceOrdersService
from app.infrastructure.excede_client import ExcedeGateway

router = APIRouter(
    dependencies=[Depends(get_api_key)],
)

# NOTE:
# main.py should do something like:
#   app.include_router(router, prefix="/api/v1/service-orders")
# so the final URLs are:
#   /api/v1/service-orders/open
#   /api/v1/service-orders/{sls_id}
#   /api/v1/service-orders/{sls_id}/operations
#   /api/v1/service-orders/{sls_id}/operations/{ops_id}/items
#   /api/v1/service-orders/{sls_id}/items
#   /api/v1/service-orders/debug/raw


@router.get(
    "/open",
    response_model=list[ServiceOrderSummary],
    summary="List open service orders",
)
def list_open_service_orders(
    branch_id: str | None = Query(default=None, description="Branch ID (BrnId) filter"),
    created_from: date | None = Query(
        default=None,
        description="Filter by created date (inclusive, local date)",
    ),
    limit: int = Query(default=50, ge=1, le=500),
    service: ServiceOrdersService = Depends(get_service_orders_service),
) -> list[ServiceOrderSummary]:
    """
    List open service orders (Posted eq 0), optionally filtered by branch and
    minimum created date.
    """
    return service.list_open_orders(
        branch_id=branch_id,
        created_from=created_from,
        limit=limit,
    )


@router.get(
    "/{sls_id}",
    response_model=ServiceOrderDetail,
    summary="Get full service order detail (header + operations + items)",
)
def get_service_order_detail(
    sls_id: str,
    service: ServiceOrdersService = Depends(get_service_orders_service),
) -> ServiceOrderDetail:
    detail = service.get_order_detail(sls_id)
    if detail is None:
        raise HTTPException(status_code=404, detail="Service order not found")
    return detail


@router.get(
    "/{sls_id}/operations",
    response_model=list[ServiceOrderOperationSummary],
    summary="List operations/jobs for a service order",
)
def get_operations_for_order(
    sls_id: str,
    service: ServiceOrdersService = Depends(get_service_orders_service),
) -> list[ServiceOrderOperationSummary]:
    return service.list_operations_for_order(sls_id)


@router.get(
    "/{sls_id}/operations/{ops_id}/items",
    response_model=list[ServiceOrderItemSummary],
    summary="List items for a specific operation on a service order",
)
def get_items_for_operation(
    sls_id: str,
    ops_id: int,
    service: ServiceOrdersService = Depends(get_service_orders_service),
) -> list[ServiceOrderItemSummary]:
    return service.list_items_for_operation(sls_id, ops_id)


@router.get(
    "/{sls_id}/items",
    response_model=list[ServiceOrderItemSummary],
    summary="List all items for a service order (across operations)",
)
def get_items_for_order(
    sls_id: str,
    service: ServiceOrdersService = Depends(get_service_orders_service),
) -> list[ServiceOrderItemSummary]:
    return service.list_items_for_order(sls_id)


@router.get(
    "/debug/raw",
    summary="DEBUG: raw SVSLS rows directly from Excede",
)
def debug_raw_service_orders(
    limit: int = Query(default=5, ge=1, le=50),
    gateway: ExcedeGateway = Depends(get_excede_gateway),
) -> list[dict[str, Any]]:
    """
    Minimal debug: WHERE = "", no filters, raw SVSLS.to_dict() rows.

    This bypasses the service and hits the gateway directly so you can inspect
    what Excede is returning at the header level.
    """
    rows = gateway.search_service_order_headers(
        where="",
        order_by=None,
        limit=limit,
    )
    return [r.to_dict() for r in rows]

# app/api/v1/vehicle_history.py
"""
Vehicle service history and cost of ownership API endpoints.

Provides endpoints for:
- Getting service history by unit ID
- Getting service history by VIN
- Getting fleet service history by customer ID
"""

from datetime import date
from typing import List

from fastapi import APIRouter, Depends, Query, HTTPException

from app.core.security import get_api_key
from app.deps import get_vehicle_history_service
from app.services.vehicle_history_service import VehicleHistoryService
from app.schemas.vehicle_history import VehicleServiceHistoryResponse

router = APIRouter(
    dependencies=[Depends(get_api_key)],
)


@router.get(
    "/vehicle-history/{unit_id}",
    response_model=VehicleServiceHistoryResponse,
    summary="Get vehicle service history by unit ID",
    description="""
    Retrieve complete service history for a vehicle by unit ID.

    Returns:
    - Vehicle information (make, model, VIN, odometer, etc.)
    - Customer information
    - Complete service history with dates, costs, and operations
    - Cost of ownership summary with totals, averages, and breakdowns

    Useful for analyzing maintenance costs and patterns for specific units.
    """,
)
def get_vehicle_history(
    unit_id: str,
    date_from: date | None = Query(
        None,
        description="Filter service records from this date (inclusive)"
    ),
    date_to: date | None = Query(
        None,
        description="Filter service records to this date (inclusive)"
    ),
    include_estimates: bool = Query(
        False,
        description="Include estimate records (default: False, posted/invoiced only)"
    ),
    limit: int = Query(
        500,
        ge=1,
        le=1000,
        description="Maximum number of service records to retrieve"
    ),
    service: VehicleHistoryService = Depends(get_vehicle_history_service),
) -> VehicleServiceHistoryResponse:
    """
    Get complete service history and cost of ownership for a vehicle by unit ID.

    Example: `/api/v1/vehicle-history/U12345?date_from=2024-01-01&include_estimates=false`
    """
    result = service.get_vehicle_service_history(
        unit_id=unit_id,
        date_from=date_from,
        date_to=date_to,
        include_estimates=include_estimates,
        limit=limit,
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail=f"Vehicle with unit ID '{unit_id}' not found"
        )

    return result


@router.get(
    "/vehicle-history/by-vin/{vin}",
    response_model=VehicleServiceHistoryResponse,
    summary="Get vehicle service history by VIN",
    description="""
    Retrieve complete service history for a vehicle by VIN number.

    This endpoint searches for the vehicle by VIN and returns the same
    comprehensive service history and cost analysis as the unit ID endpoint.

    Useful when you have the VIN but not the internal unit ID.
    """,
)
def get_vehicle_history_by_vin(
    vin: str,
    date_from: date | None = Query(
        None,
        description="Filter service records from this date (inclusive)"
    ),
    date_to: date | None = Query(
        None,
        description="Filter service records to this date (inclusive)"
    ),
    include_estimates: bool = Query(
        False,
        description="Include estimate records (default: False, posted/invoiced only)"
    ),
    limit: int = Query(
        500,
        ge=1,
        le=1000,
        description="Maximum number of service records to retrieve"
    ),
    service: VehicleHistoryService = Depends(get_vehicle_history_service),
) -> VehicleServiceHistoryResponse:
    """
    Get complete service history and cost of ownership for a vehicle by VIN.

    Example: `/api/v1/vehicle-history/by-vin/1HGBH41JXMN109186?date_from=2024-01-01`
    """
    result = service.get_vehicle_service_history_by_vin(
        vin=vin,
        date_from=date_from,
        date_to=date_to,
        include_estimates=include_estimates,
        limit=limit,
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail=f"Vehicle with VIN '{vin}' not found"
        )

    return result


@router.get(
    "/vehicle-history/customer/{cus_id}",
    response_model=List[VehicleServiceHistoryResponse],
    summary="Get service history for all customer vehicles (fleet)",
    description="""
    Retrieve service history for all vehicles owned by a specific customer.

    Returns an array of vehicle service history responses, one for each vehicle
    in the customer's fleet. Each entry includes:
    - Vehicle information
    - Complete service history for that vehicle
    - Cost of ownership summary for that vehicle

    Perfect for analyzing total fleet maintenance costs and patterns across
    multiple units owned by your company or a specific customer.
    """,
)
def get_customer_fleet_history(
    cus_id: str,
    date_from: date | None = Query(
        None,
        description="Filter service records from this date (inclusive)"
    ),
    date_to: date | None = Query(
        None,
        description="Filter service records to this date (inclusive)"
    ),
    include_estimates: bool = Query(
        False,
        description="Include estimate records (default: False, posted/invoiced only)"
    ),
    limit_per_vehicle: int = Query(
        100,
        ge=1,
        le=500,
        description="Maximum service records per vehicle"
    ),
    max_vehicles: int = Query(
        50,
        ge=1,
        le=200,
        description="Maximum number of vehicles to retrieve"
    ),
    service: VehicleHistoryService = Depends(get_vehicle_history_service),
) -> List[VehicleServiceHistoryResponse]:
    """
    Get service history for all vehicles owned by a customer (fleet analysis).

    Example: `/api/v1/vehicle-history/customer/C001?date_from=2024-01-01&max_vehicles=20`

    Returns empty array if customer has no vehicles or no service history found.
    """
    results = service.get_customer_fleet_history(
        cus_id=cus_id,
        date_from=date_from,
        date_to=date_to,
        include_estimates=include_estimates,
        limit_per_vehicle=limit_per_vehicle,
        max_vehicles=max_vehicles,
    )

    # Note: We return empty array rather than 404 for customer with no vehicles
    # This is a valid scenario (new customer, all vehicles sold, etc.)
    return results

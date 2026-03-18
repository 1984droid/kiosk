# app/services/vehicle_history_service.py
"""
Service layer for vehicle service history and cost of ownership analysis.

This service:
- Retrieves vehicle and customer information
- Fetches service history from Excede
- Calculates cost of ownership metrics
- Provides multiple query methods (by unit ID, VIN, customer fleet)
"""

from __future__ import annotations

import logging
from datetime import date
from typing import List, Optional

from excede_sdk.excede_api_client.models.svsls import SVSLS

from app.infrastructure.excede_client import ExcedeGateway
from app.services.meta_service import MetaService
from app.services.service_orders_service import ServiceOrdersService
from app.services.redis_cache_service import RedisCacheService
from app.mappers.vehicle_history import (
    excede_vhvin_to_vehicle_dto,
    excede_cocus_to_customer_dto,
    vehicle_dto_to_info,
    customer_dto_to_info,
    svsls_to_history_entry,
    svslsitm_to_service_item,
    calculate_cost_summary,
)
from app.schemas.vehicle_history import (
    VehicleServiceHistoryResponse,
    VehicleInfo,
    CustomerInfo,
    ServiceHistoryEntry,
    ServiceItem,
    VehicleDTO,
    CustomerDTO,
)

logger = logging.getLogger(__name__)


class VehicleHistoryService:
    """
    Service for retrieving vehicle service history and cost of ownership analysis.

    Uses Redis caching for:
    - Vehicle lookups (1 hour TTL)
    - Customer lookups (1 hour TTL)
    - Service history queries (5 minutes TTL - fresher data for active work)
    """

    def __init__(
        self,
        gateway: ExcedeGateway,
        meta: MetaService,
        service_orders: ServiceOrdersService,
        cache: RedisCacheService,
    ) -> None:
        self._gateway = gateway
        self._meta = meta
        self._service_orders = service_orders
        self._cache = cache

    def get_vehicle_service_history(
        self,
        unit_id: str,
        date_from: date | None = None,
        date_to: date | None = None,
        include_estimates: bool = False,
        limit: int = 500,
    ) -> VehicleServiceHistoryResponse | None:
        """
        Get complete service history for a vehicle by unit ID.

        Args:
            unit_id: Vehicle unit ID (VHVIN.Id)
            date_from: Optional start date filter
            date_to: Optional end date filter
            include_estimates: If True, include estimate records (default: False, posted only)
            limit: Maximum number of service records to retrieve

        Returns:
            VehicleServiceHistoryResponse with vehicle info, service history, and cost summary
            None if vehicle not found

        Uses Redis cache with 5-minute TTL for complete results.
        """
        # Build cache key based on all parameters
        date_from_str = date_from.isoformat() if date_from else "none"
        date_to_str = date_to.isoformat() if date_to else "none"
        cache_key = f"vehicle_history:{unit_id}:{date_from_str}:{date_to_str}:{include_estimates}:{limit}"

        # Try cache first
        cached = self._cache.get(cache_key)
        if cached:
            logger.debug(f"Cache HIT for vehicle history {unit_id}")
            return VehicleServiceHistoryResponse(**cached)

        logger.info(f"Cache MISS - Fetching service history for vehicle {unit_id}")

        # 1. Get vehicle information (with caching)
        vehicle_dto = self._get_vehicle_dto(unit_id)
        if not vehicle_dto:
            logger.warning(f"Vehicle {unit_id} not found")
            return None

        # 2. Get customer information (with caching)
        customer_info = self._get_customer_info(vehicle_dto.customer_id)

        # 3. Get branch name
        branch_name = self._get_branch_name(vehicle_dto.branch_id)

        # 4. Get vehicle condition and status labels from COLOOKUP
        condition_label = self._meta.get_vehicle_condition_label(vehicle_dto.condition)
        status_label = self._meta.get_vehicle_status_label(vehicle_dto.status)

        # 5. Build VehicleInfo
        vehicle_info = vehicle_dto_to_info(
            vehicle_dto,
            customer_info,
            branch_name,
            condition_label,
            status_label,
        )

        # 6. Get service history
        service_history = self._build_service_history(
            unit_id=unit_id,
            date_from=date_from,
            date_to=date_to,
            include_estimates=include_estimates,
            limit=limit,
        )

        # 7. Calculate cost summary
        cost_summary = calculate_cost_summary(service_history, date_from, date_to)

        result = VehicleServiceHistoryResponse(
            vehicle=vehicle_info,
            service_history=service_history,
            cost_summary=cost_summary,
        )

        # Cache the complete result for 5 minutes (300 seconds)
        self._cache.set(cache_key, result.model_dump(), ttl_seconds=300)
        logger.debug(f"Cached vehicle history for {unit_id}")

        return result

    def get_vehicle_service_history_by_vin(
        self,
        vin: str,
        date_from: date | None = None,
        date_to: date | None = None,
        include_estimates: bool = False,
        limit: int = 500,
    ) -> VehicleServiceHistoryResponse | None:
        """
        Get complete service history for a vehicle by VIN.

        Args:
            vin: Vehicle VIN
            date_from: Optional start date filter
            date_to: Optional end date filter
            include_estimates: If True, include estimate records
            limit: Maximum number of service records to retrieve

        Returns:
            VehicleServiceHistoryResponse or None if vehicle not found

        Uses Redis cache for VIN-to-unit-id mapping (1 hour TTL).
        """
        logger.info(f"Searching for vehicle by VIN: {vin}")

        # Try to get unit_id from cache (VIN-to-unit-id mapping)
        vin_cache_key = f"vin_to_unit:{vin}"
        cached_unit_id = self._cache.get(vin_cache_key)

        if cached_unit_id:
            logger.debug(f"Cache HIT for VIN {vin} -> unit_id {cached_unit_id}")
            unit_id = cached_unit_id
        else:
            # Cache miss - search for vehicle by VIN
            logger.debug(f"Cache MISS for VIN {vin}")
            vehicles = self._gateway.search_vehicles(where=f'Vin eq "{vin}"', limit=1)

            if not vehicles:
                logger.warning(f"Vehicle with VIN {vin} not found")
                return None

            # Use the first match (VINs should be unique)
            vehicle_record = vehicles[0]
            vehicle_dto = excede_vhvin_to_vehicle_dto(vehicle_record)
            unit_id = vehicle_dto.id

            # Cache VIN-to-unit-id mapping for 1 hour (VINs don't change)
            self._cache.set(vin_cache_key, unit_id, ttl_seconds=3600)
            logger.debug(f"Cached VIN {vin} -> unit_id {unit_id}")

        # Delegate to unit_id method (which has its own caching)
        return self.get_vehicle_service_history(
            unit_id=unit_id,
            date_from=date_from,
            date_to=date_to,
            include_estimates=include_estimates,
            limit=limit,
        )

    def get_customer_fleet_history(
        self,
        cus_id: str,
        date_from: date | None = None,
        date_to: date | None = None,
        include_estimates: bool = False,
        limit_per_vehicle: int = 100,
        max_vehicles: int = 50,
    ) -> List[VehicleServiceHistoryResponse]:
        """
        Get service history for all vehicles owned by a customer.

        Args:
            cus_id: Customer ID (COCUS.Id)
            date_from: Optional start date filter
            date_to: Optional end date filter
            include_estimates: If True, include estimate records
            limit_per_vehicle: Max service records per vehicle
            max_vehicles: Maximum number of vehicles to retrieve

        Returns:
            List of VehicleServiceHistoryResponse (one per vehicle)
        """
        logger.info(f"Fetching fleet history for customer {cus_id}")

        # Search for all vehicles owned by this customer
        vehicles = self._gateway.search_vehicles(
            where=f'CusId eq "{cus_id}"',
            order_by="Id",
            limit=max_vehicles,
        )

        if not vehicles:
            logger.warning(f"No vehicles found for customer {cus_id}")
            return []

        logger.info(f"Found {len(vehicles)} vehicles for customer {cus_id}")

        # Get service history for each vehicle
        results: List[VehicleServiceHistoryResponse] = []
        for vehicle_record in vehicles:
            vehicle_dto = excede_vhvin_to_vehicle_dto(vehicle_record)
            history = self.get_vehicle_service_history(
                unit_id=vehicle_dto.id,
                date_from=date_from,
                date_to=date_to,
                include_estimates=include_estimates,
                limit=limit_per_vehicle,
            )
            if history:
                results.append(history)

        return results

    # ------------------------------------------------------------------ #
    # Private helper methods (with caching)
    # ------------------------------------------------------------------ #

    def _get_vehicle_dto(self, unit_id: str) -> VehicleDTO | None:
        """
        Get vehicle DTO with Redis caching (1 hour TTL).

        Args:
            unit_id: Vehicle unit ID

        Returns:
            VehicleDTO or None if not found
        """
        cache_key = f"vehicle_dto:{unit_id}"

        # Try cache first
        cached = self._cache.get(cache_key)
        if cached:
            logger.debug(f"Cache HIT for vehicle {unit_id}")
            return VehicleDTO(**cached)

        # Cache miss - fetch from Excede
        logger.debug(f"Cache MISS for vehicle {unit_id}")
        vehicle_record = self._gateway.get_vehicle_by_id(unit_id)
        if not vehicle_record:
            return None

        vehicle_dto = excede_vhvin_to_vehicle_dto(vehicle_record)

        # Cache for 1 hour (3600 seconds) - vehicles don't change often
        self._cache.set(cache_key, vehicle_dto.model_dump(), ttl_seconds=3600)

        return vehicle_dto

    def _get_customer_info(self, cus_id: Optional[str]) -> CustomerInfo:
        """
        Get customer info with Redis caching (1 hour TTL).

        Args:
            cus_id: Customer ID

        Returns:
            CustomerInfo (placeholder if customer not found)
        """
        if not cus_id:
            return CustomerInfo(id="UNKNOWN", name="No Customer")

        cache_key = f"customer_info:{cus_id}"

        # Try cache first
        cached = self._cache.get(cache_key)
        if cached:
            logger.debug(f"Cache HIT for customer {cus_id}")
            return CustomerInfo(**cached)

        # Cache miss - fetch from Excede
        logger.debug(f"Cache MISS for customer {cus_id}")
        customer_record = self._gateway.get_customer_by_id(cus_id)
        if not customer_record:
            logger.warning(f"Customer {cus_id} not found")
            # Return placeholder but don't cache it
            return CustomerInfo(id=cus_id, name=f"Customer {cus_id}")

        customer_dto = excede_cocus_to_customer_dto(customer_record)
        customer_info = customer_dto_to_info(customer_dto)

        # Cache for 1 hour (3600 seconds) - customer info doesn't change often
        self._cache.set(cache_key, customer_info.model_dump(), ttl_seconds=3600)

        return customer_info

    def _get_branch_name(self, branch_id: Optional[str]) -> Optional[str]:
        """
        Get branch name from meta service.

        Args:
            branch_id: Branch ID

        Returns:
            Branch name or None
        """
        if not branch_id:
            return None

        branches = self._meta.get_branches()
        branch_dict = {b.id: b.name for b in branches}
        return branch_dict.get(branch_id)

    def _build_service_history(
        self,
        unit_id: str,
        date_from: date | None,
        date_to: date | None,
        include_estimates: bool,
        limit: int,
    ) -> List[ServiceHistoryEntry]:
        """
        Build service history entries from SVSLS records.

        Args:
            unit_id: Vehicle unit ID
            date_from: Optional start date
            date_to: Optional end date
            include_estimates: Include estimates or posted orders only
            limit: Max records to retrieve

        Returns:
            List of ServiceHistoryEntry
        """
        # Build WHERE clause
        where_parts = [f'UntId eq "{unit_id}"']

        # Filter by posted status
        if not include_estimates:
            where_parts.append("Posted eq 1")  # Only invoiced orders
        else:
            # Include both posted and estimate
            # No filter needed, or you could add: (Posted eq 1 or Estimate eq 1)
            pass

        # Date filters (if provided)
        # Note: Excede uses DateInvoice for posted orders, DateOpen for estimates
        # For simplicity, we'll filter on DateOpen which exists for all orders
        if date_from:
            date_from_str = date_from.isoformat()
            where_parts.append(f"DateOpen ge datetime'{date_from_str}T00:00:00'")

        if date_to:
            date_to_str = date_to.isoformat()
            where_parts.append(f"DateOpen le datetime'{date_to_str}T23:59:59'")

        where_clause = " and ".join(where_parts)

        logger.debug(f"Service history WHERE clause: {where_clause}")

        # Search service orders
        service_orders = self._gateway.search_service_order_headers(
            where=where_clause,
            order_by="DateOpen desc",
            limit=limit,
        )

        if not service_orders:
            logger.info(f"No service history found for vehicle {unit_id}")
            return []

        logger.info(f"Found {len(service_orders)} service orders for vehicle {unit_id}")

        # Convert to ServiceHistoryEntry
        # Get branch name lookup
        branches = self._meta.get_branches()
        branch_name_by_id = {b.id: b.name for b in branches}
        status_label_lookup = self._meta.status_label_for

        history_entries: List[ServiceHistoryEntry] = []

        for so in service_orders:
            # Count operations
            ops_count = getattr(so, "count_jobs", 0) or 0

            # Fetch items for this service order
            sls_id = str(so.id) if hasattr(so, "id") else ""
            items = self._get_service_order_items(sls_id)

            # Get branch name
            branch_id = so.brn_id if hasattr(so, "brn_id") else None
            branch_name = branch_name_by_id.get(str(branch_id), None) if branch_id else None

            # Map to entry
            entry = svsls_to_history_entry(
                header=so,
                operations_count=ops_count,
                items_count=len(items),
                items=items,
                branch_name=branch_name,
                status_label_lookup=status_label_lookup,
            )
            history_entries.append(entry)

        return history_entries

    def _get_service_order_items(self, sls_id: str) -> List[ServiceItem]:
        """
        Fetch and map all items (parts and labor) for a service order.

        Args:
            sls_id: Service order ID (SVSLS.Id)

        Returns:
            List of ServiceItem
        """
        if not sls_id:
            return []

        # Fetch items from SVSLSITM table
        item_records = self._gateway.search_service_order_items(
            where=f'SlsId eq "{sls_id}"',
            limit=500,  # Max items per service order
        )

        if not item_records:
            return []

        # Map items using the mapper function
        items: List[ServiceItem] = []
        for item_record in item_records:
            service_item = svslsitm_to_service_item(
                item=item_record,
                item_type_label_lookup=self._meta.get_label,
                employee_name_lookup=self._meta.employee_name_for,
            )
            items.append(service_item)

        return items

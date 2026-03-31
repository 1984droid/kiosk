from __future__ import annotations

from functools import lru_cache

from fastapi import Depends

from excede_sdk.config import Settings as ExcedeSettings
from excede_sdk.client import ExcedeClient as SdkExcedeClient

from app.infrastructure.excede_client import ExcedeGateway
from app.services.dashboard_service import DashboardService
from app.services.service_orders_service import ServiceOrdersService
from app.services.meta_service import MetaService
from app.services.wip_service import WIPService
from app.services.kiosk_service import KioskService
from app.services.kiosk_config_service import KioskConfigService
from app.services.kiosk_cache_service import KioskCacheService
from app.services.redis_cache_service import RedisCacheService
from app.services.cached_kiosk_service import CachedKioskService
from app.services.part_management_service import PartManagementService
from app.services.sales_report_service import SalesReportService
from app.services.sales_report_workflow_service import SalesReportWorkflowService
from app.services.vehicle_history_service import VehicleHistoryService



# ----- Excede SDK wiring -------------------------------------------------


@lru_cache
def get_excede_settings() -> ExcedeSettings:
    return ExcedeSettings()

@lru_cache
def get_excede_sdk() -> SdkExcedeClient:
    settings = get_excede_settings()
    return SdkExcedeClient(settings=settings)

def get_excede_gateway(
    sdk: SdkExcedeClient = Depends(get_excede_sdk),
) -> ExcedeGateway:
    return ExcedeGateway(sdk)

# NEW: Meta / lookup service
@lru_cache
def get_meta_service(
    gateway: ExcedeGateway = Depends(get_excede_gateway),
) -> MetaService:
    # lru_cache here means:
    # - one MetaService instance per process
    # - its internal TTL caching works across all requests
    return MetaService(gateway)

# ----- Services wiring ---------------------------------------------------


def get_dashboard_service(
    gateway: ExcedeGateway = Depends(get_excede_gateway),
) -> DashboardService:
    return DashboardService(gateway)


def get_service_orders_service(
    gateway: ExcedeGateway = Depends(get_excede_gateway),
    meta: MetaService = Depends(get_meta_service),
) -> ServiceOrdersService:
    return ServiceOrdersService(gateway, meta)


def get_wip_service(
    gateway: ExcedeGateway = Depends(get_excede_gateway),
    meta: MetaService = Depends(get_meta_service),
    service_orders: ServiceOrdersService = Depends(get_service_orders_service),
) -> WIPService:
    return WIPService(gateway, meta, service_orders)


@lru_cache
def get_kiosk_config_service() -> KioskConfigService:
    """Singleton config service"""
    return KioskConfigService()


@lru_cache
def get_kiosk_cache_service() -> RedisCacheService:
    """
    Singleton Redis cache service with 60 second default TTL

    Shared across all workers for optimal performance!
    Falls back to in-memory if Redis is unavailable.
    """
    return RedisCacheService(
        host='localhost',
        port=6969,  # Your Redis is configured on port 6969
        db=0,
        default_ttl=300,  # 5 minutes for kiosk refresh interval
        password=None  # Add password here if Redis has auth enabled
    )


@lru_cache
def get_redis_cache() -> RedisCacheService:
    """
    Singleton Redis cache service for billed analytics and other long-lived caches.
    24-hour TTL for data kept warm by data_refresher_service.
    """
    return RedisCacheService(
        host='localhost',
        port=6969,
        db=0,
        default_ttl=86400,  # 24 hours - refresher keeps it warm
        password=None
    )


def get_kiosk_service(
    gateway: ExcedeGateway = Depends(get_excede_gateway),
    config: KioskConfigService = Depends(get_kiosk_config_service),
) -> KioskService:
    return KioskService(gateway, config)


def get_cached_kiosk_service(
    kiosk_service: KioskService = Depends(get_kiosk_service),
    cache_service: RedisCacheService = Depends(get_kiosk_cache_service),
) -> CachedKioskService:
    """Get cached kiosk service (use this for API endpoints!)"""
    return CachedKioskService(kiosk_service, cache_service)


def get_part_management_service(
    sdk: SdkExcedeClient = Depends(get_excede_sdk),
) -> PartManagementService:
    """Get part management service for parts operations"""
    return PartManagementService(sdk)


def get_sales_report_service(
    gateway: ExcedeGateway = Depends(get_excede_gateway),
) -> SalesReportService:
    """Get sales report service for generating commission reports"""
    return SalesReportService(gateway)


def get_sales_workflow_service(
    sales_service: SalesReportService = Depends(get_sales_report_service),
) -> SalesReportWorkflowService:
    """Get sales workflow service for complete report workflow with Excel refresh"""
    return SalesReportWorkflowService(sales_service)


def get_vehicle_history_service(
    gateway: ExcedeGateway = Depends(get_excede_gateway),
    meta: MetaService = Depends(get_meta_service),
    service_orders: ServiceOrdersService = Depends(get_service_orders_service),
    cache: RedisCacheService = Depends(get_redis_cache),
) -> VehicleHistoryService:
    """
    Get vehicle history service for service history and cost of ownership analysis.

    Uses Redis cache with:
    - 1 hour TTL for vehicle/customer lookups
    - 5 minute TTL for service history queries
    """
    return VehicleHistoryService(gateway, meta, service_orders, cache)


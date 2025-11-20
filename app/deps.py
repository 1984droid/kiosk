from __future__ import annotations

from functools import lru_cache

from fastapi import Depends

from excede_sdk.config import Settings as ExcedeSettings
from excede_sdk.client import ExcedeClient as SdkExcedeClient

from app.infrastructure.excede_client import ExcedeGateway
from app.services.dashboard_service import DashboardService
from app.services.calendar_service import CalendarService
from app.services.service_orders_service import ServiceOrdersService
from app.services.meta_service import MetaService
from app.services.wip_service import WIPService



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


def get_calendar_service(
    gateway: ExcedeGateway = Depends(get_excede_gateway),
) -> CalendarService:
    return CalendarService(gateway)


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


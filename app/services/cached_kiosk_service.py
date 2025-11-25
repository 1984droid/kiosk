# app/services/cached_kiosk_service.py
"""
Cached wrapper for KioskService

Adds caching layer to expensive kiosk dashboard queries.
"""
import logging
from typing import Optional
from functools import wraps

from app.services.kiosk_service import KioskService
from app.services.kiosk_cache_service import KioskCacheService
from app.schemas.kiosk import (
    ShopFloorDashboard,
    ServiceDeskDashboard,
    ManagementDashboard,
    ShopPerformanceMetrics,
    TechnicianGridView,
    ServiceWriterMetrics,
    ServiceWritersSummary,
    QualityMetrics,
    FlowMetrics,
    DailyMission,
    TeamStreaks,
)

logger = logging.getLogger(__name__)


class CachedKioskService:
    """
    Cached wrapper for KioskService

    Caches expensive dashboard queries with configurable TTL.
    Uses Redis for shared cache across all workers.
    Default TTL: 300 seconds (5 minutes) for kiosk refresh interval
    """

    def __init__(self, kiosk_service: KioskService, cache_service: KioskCacheService):
        self._service = kiosk_service
        self._cache = cache_service

    def _get_cache_key(self, prefix: str, branch_id: Optional[str] = None, **kwargs) -> str:
        """Generate cache key from prefix and parameters"""
        parts = [prefix]
        if branch_id:
            parts.append(f"branch:{branch_id}")
        for k, v in sorted(kwargs.items()):
            if v is not None:
                parts.append(f"{k}:{v}")
        return ":".join(parts)

    # ================================================================
    # COMPLETE DASHBOARDS (300 second / 5 minute cache)
    # ================================================================

    def get_shop_floor_dashboard(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 300
    ) -> ShopFloorDashboard:
        """Get shop floor dashboard (cached) - 5 minute TTL for kiosk refresh"""
        cache_key = self._get_cache_key("shop_floor", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        logger.info(f"Computing shop floor dashboard (branch_id={branch_id})")
        result = self._service.get_shop_floor_dashboard(branch_id)
        self._cache.set(cache_key, result, ttl_seconds=ttl_seconds)
        return result

    def get_service_desk_dashboard(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 300
    ) -> ServiceDeskDashboard:
        """Get service desk dashboard (cached) - 5 minute TTL for kiosk refresh"""
        cache_key = self._get_cache_key("service_desk", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        logger.info(f"Computing service desk dashboard (branch_id={branch_id})")
        result = self._service.get_service_desk_dashboard(branch_id)
        self._cache.set(cache_key, result, ttl_seconds=ttl_seconds)
        return result

    def get_management_dashboard(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 300
    ) -> ManagementDashboard:
        """Get management dashboard (cached) - 5 minute TTL for kiosk refresh"""
        cache_key = self._get_cache_key("management", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        logger.info(f"Computing management dashboard (branch_id={branch_id})")
        result = self._service.get_management_dashboard(branch_id)
        self._cache.set(cache_key, result, ttl_seconds=ttl_seconds)
        return result

    # ================================================================
    # INDIVIDUAL METRICS (shorter cache for granular updates)
    # ================================================================

    def get_shop_performance(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 30
    ) -> ShopPerformanceMetrics:
        """Get shop performance metrics (cached)"""
        cache_key = self._get_cache_key("shop_performance", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        result = self._service.get_shop_performance(branch_id)
        self._cache.set(cache_key, result)
        return result

    def get_technician_grid(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 30
    ) -> TechnicianGridView:
        """Get technician grid (cached)"""
        cache_key = self._get_cache_key("technician_grid", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        result = self._service.get_technician_grid(branch_id)
        self._cache.set(cache_key, result)
        return result

    def get_service_writer_metrics(
        self,
        branch_id: Optional[str] = None,
        emp_id: Optional[str] = None,
        ttl_seconds: int = 60
    ) -> ServiceWriterMetrics:
        """Get service writer metrics (cached)"""
        cache_key = self._get_cache_key("service_writer", branch_id, emp_id=emp_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        result = self._service.get_service_writer_metrics(branch_id, emp_id)
        self._cache.set(cache_key, result)
        return result

    def get_service_writers_summary(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 60
    ) -> ServiceWritersSummary:
        """Get service writers summary (cached)"""
        cache_key = self._get_cache_key("service_writers", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        result = self._service.get_service_writers_summary(branch_id)
        self._cache.set(cache_key, result)
        return result

    def get_quality_metrics(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 300
    ) -> QualityMetrics:
        """Get quality metrics (cached - longer TTL as it changes slowly)"""
        cache_key = self._get_cache_key("quality", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        result = self._service.get_quality_metrics(branch_id)
        self._cache.set(cache_key, result)
        return result

    def get_flow_metrics(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 45
    ) -> FlowMetrics:
        """Get flow metrics (cached)"""
        cache_key = self._get_cache_key("flow", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        result = self._service.get_flow_metrics(branch_id)
        self._cache.set(cache_key, result)
        return result

    def get_daily_mission(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 60
    ) -> DailyMission:
        """Get daily mission (cached)"""
        cache_key = self._get_cache_key("daily_mission", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        result = self._service.get_daily_mission(branch_id)
        self._cache.set(cache_key, result)
        return result

    def get_team_streaks(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 300
    ) -> TeamStreaks:
        """Get team streaks (cached - longer TTL)"""
        cache_key = self._get_cache_key("team_streaks", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            return cached

        result = self._service.get_team_streaks(branch_id)
        self._cache.set(cache_key, result)
        return result

    # ================================================================
    # CACHE MANAGEMENT
    # ================================================================

    def invalidate_all(self) -> None:
        """Invalidate all cached kiosk data"""
        self._cache.clear()
        logger.info("All kiosk cache invalidated")

    def invalidate_branch(self, branch_id: str) -> None:
        """Invalidate all cached data for a specific branch"""
        self._cache.invalidate_pattern(f"branch:{branch_id}")
        logger.info(f"Cache invalidated for branch {branch_id}")

    def get_cache_stats(self):
        """Get cache statistics"""
        return self._cache.get_stats()

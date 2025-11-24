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
        # ALWAYS include branch_id in cache key, even if None
        parts.append(f"branch:{branch_id or 'all'}")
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
        ttl_seconds: int = 900
    ) -> ShopFloorDashboard:
        """
        Get shop floor dashboard from cache ONLY (read-only mode)

        The data refresher service keeps Redis updated every 4 minutes with 15-minute TTL.
        This endpoint just reads pre-computed data for instant responses.
        """
        cache_key = self._get_cache_key("shop_floor", branch_id)
        logger.info(f"[READ-ONLY] Requesting shop floor dashboard (branch_id={branch_id}, cache_key={cache_key})")
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            # Deserialize dict to Pydantic model
            if isinstance(cached, dict):
                cached = ShopFloorDashboard(**cached)
            
            # Validate cached data matches requested branch
            cached_branch = cached.branch_id

            # Strict validation: cache must match exactly (including None)
            if cached_branch != branch_id:
                logger.warning(f"Cache data mismatch! Requested branch={branch_id}, cached branch={cached_branch}. Invalidating cache.")
                self._cache.invalidate(cache_key)
                cached = None
            else:
                logger.info(f"✅ Cache HIT for branch={branch_id} (instant response)")
                return cached

        # Cache MISS - data refresher hasn't populated this yet
        logger.error(f"❌ Cache MISS for branch={branch_id}! Data refresher service may not be running or hasn't reached this branch yet.")

        # STRICT READ-ONLY MODE: Do NOT compute on-demand, return error instead
        # This prevents polluting Redis with bad data from typos or invalid branch IDs
        from fastapi import HTTPException
        raise HTTPException(
            status_code=503,
            detail=f"Dashboard data not ready for branch {branch_id}. Data refresher service may be running its first cycle."
        )

    def get_service_desk_dashboard(
        self,
        branch_id: Optional[str] = None,
        ttl_seconds: int = 300
    ) -> ServiceDeskDashboard:
        """Get service desk dashboard (cached) - 5 minute TTL for kiosk refresh"""
        cache_key = self._get_cache_key("service_desk", branch_id)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            if isinstance(cached, dict):
                cached = ServiceDeskDashboard(**cached)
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
            if isinstance(cached, dict):
                cached = ManagementDashboard(**cached)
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
            if isinstance(cached, dict):
                cached = ShopPerformanceMetrics(**cached)
            return cached

        result = self._service.get_shop_performance(branch_id)
        self._cache.set(cache_key, result)
        return result

    def get_technician_grid(
        self,
        branch_id: Optional[str] = None,
        page: int = 1,
        page_size: int = 12,
        ttl_seconds: int = 30
    ) -> TechnicianGridView:
        """Get technician grid (cached)"""
        cache_key = self._get_cache_key("technician_grid", branch_id, page=page, page_size=page_size)
        cached = self._cache.get(cache_key, ttl_seconds=ttl_seconds)

        if cached is not None:
            if isinstance(cached, dict):
                cached = TechnicianGridView(**cached)
            return cached

        result = self._service.get_technician_grid(branch_id, page, page_size)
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
            if isinstance(cached, dict):
                cached = ServiceWriterMetrics(**cached)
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
            if isinstance(cached, dict):
                cached = ServiceWritersSummary(**cached)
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
            if isinstance(cached, dict):
                cached = QualityMetrics(**cached)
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
            if isinstance(cached, dict):
                cached = FlowMetrics(**cached)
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
            if isinstance(cached, dict):
                cached = DailyMission(**cached)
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
            if isinstance(cached, dict):
                cached = TeamStreaks(**cached)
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

# app/api/v1/kiosk.py
"""
Kiosk Dashboard API Endpoints

Provides endpoints for large-screen, always-on dashboards:
- Shop floor (technician view)
- Service desk (writer/advisor view)
- Management overview

All endpoints support optional branch filtering.
Designed for 1-5 minute refresh intervals.
"""
from fastapi import APIRouter, Depends, Query, HTTPException
from datetime import date
from typing import Optional

from app.core.security import get_api_key
from app.deps import get_cached_kiosk_service, get_kiosk_config_service, get_kiosk_cache_service
from app.services.cached_kiosk_service import CachedKioskService
from app.services.kiosk_config_service import KioskConfigService
from app.services.kiosk_cache_service import KioskCacheService
from app.schemas.kiosk import (
    ShopPerformanceMetrics,
    TechnicianGridView,
    ServiceWriterMetrics,
    ServiceWritersSummary,
    QualityMetrics,
    FlowMetrics,
    DailyMission,
    TeamStreaks,
    ShopFloorDashboard,
    ServiceDeskDashboard,
    ManagementDashboard,
    BranchTargets,
    ShopTargets,
    SafetyMetrics,
)

router = APIRouter(dependencies=[Depends(get_api_key)])


# ============================================================================
# COMPLETE DASHBOARDS (SINGLE ENDPOINT FOR FULL VIEW)
# ============================================================================

@router.get("/shop-floor", response_model=ShopFloorDashboard)
def get_shop_floor_dashboard(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> ShopFloorDashboard:
    """
    Get complete shop floor dashboard for technician-focused kiosk displays.

    Includes:
    - Shop performance scoreboard
    - Technician grid (all techs with current jobs, queue, stats)
    - Daily mission progress
    - Team streaks and achievements

    **Refresh interval: 1-2 minutes recommended**
    """
    return kiosk_service.get_shop_floor_dashboard(branch_id)


@router.get("/service-desk", response_model=ServiceDeskDashboard)
def get_service_desk_dashboard(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> ServiceDeskDashboard:
    """
    Get service desk dashboard for service writer/advisor displays.

    Includes:
    - Service writer metrics
    - Quality metrics
    - Job flow and blockers
    - Shop performance overview

    **Refresh interval: 2-5 minutes recommended**
    """
    return kiosk_service.get_service_desk_dashboard(branch_id)


@router.get("/management", response_model=ManagementDashboard)
def get_management_dashboard(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> ManagementDashboard:
    """
    Get management/executive dashboard for high-level overview.

    Includes:
    - Shop performance
    - Quality metrics
    - Team streaks
    - Job flow
    - Writer summary

    **Refresh interval: 5 minutes recommended**
    """
    return kiosk_service.get_management_dashboard(branch_id)


# ============================================================================
# INDIVIDUAL METRIC ENDPOINTS (FOR CUSTOM LAYOUTS)
# ============================================================================

@router.get("/metrics/shop-performance", response_model=ShopPerformanceMetrics)
def get_shop_performance(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> ShopPerformanceMetrics:
    """
    Get shop-wide performance metrics (scoreboard).

    **Metrics:**
    - Vehicles completed today vs target
    - Billable hours today vs target
    - On-time delivery rate
    - Backlog (jobs and hours in queue)
    - Active techs and techs at target
    """
    return kiosk_service.get_shop_performance(branch_id)


@router.get("/metrics/technicians", response_model=TechnicianGridView)
def get_technician_grid(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    page: int = Query(default=1, ge=1, description="Page number (1-indexed)"),
    page_size: int = Query(default=12, ge=1, le=50, description="Techs per page (default 12 for 3x4 grid)"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> TechnicianGridView:
    """
    Get technician grid with daily stats for all techs (paginated).

    **Each tech includes:**
    - Hours billable vs target
    - Jobs completed
    - Efficiency percentage (sorted by this, highest first)
    - Current job (if punched in)
    - Queued jobs
    - Efficiency streak (days at/above 100%)

    **Pagination:**
    - Default: 12 techs per page (3 columns x 4 rows)
    - Use `page` and `page_size` to navigate
    - Response includes `total_pages` and `has_more`
    """
    return kiosk_service.get_technician_grid(branch_id, page, page_size)


@router.get("/metrics/service-writers/{emp_id}", response_model=ServiceWriterMetrics)
def get_service_writer_metrics(
    emp_id: str,
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> ServiceWriterMetrics:
    """
    Get metrics for a specific service writer.

    **Metrics:**
    - Quotes created/approved today
    - Conversion rate (30-day average)
    - Average approval time
    - Jobs waiting on customer
    - On-time promise rate
    """
    return kiosk_service.get_service_writer_metrics(branch_id, emp_id)


@router.get("/metrics/service-writers", response_model=ServiceWritersSummary)
def get_service_writers_summary(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> ServiceWritersSummary:
    """
    Get summary of all service writers.

    Includes individual writer metrics plus shop-wide averages.
    """
    return kiosk_service.get_service_writers_summary(branch_id)


@router.get("/metrics/quality", response_model=QualityMetrics)
def get_quality_metrics(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> QualityMetrics:
    """
    Get quality and safety metrics.

    **Metrics:**
    - Comeback rate (30-day)
    - First-time-fix rate
    - Days since last safety incident
    - Comeback-free streak
    - Milestone achievements (30/60/90 days)
    """
    return kiosk_service.get_quality_metrics(branch_id)


@router.get("/metrics/flow", response_model=FlowMetrics)
def get_flow_metrics(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> FlowMetrics:
    """
    Get job flow and blocker metrics.

    **Metrics:**
    - Jobs by status (in progress, ready to repair, waiting parts, etc.)
    - Blocked jobs with details
    - Total blocked hours
    """
    return kiosk_service.get_flow_metrics(branch_id)


@router.get("/metrics/daily-mission", response_model=DailyMission)
def get_daily_mission(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> DailyMission:
    """
    Get today's daily mission/goal with progress.

    **Mission includes:**
    - Vehicle completion goal
    - Hours goal
    - On-time delivery goal
    - Overall progress percentage
    """
    return kiosk_service.get_daily_mission(branch_id)


@router.get("/metrics/team-streaks", response_model=TeamStreaks)
def get_team_streaks(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    kiosk_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> TeamStreaks:
    """
    Get team-wide streaks and achievements.

    **Streaks:**
    - Techs at target
    - Team efficiency
    - Comeback-free days
    - Safety incident-free days
    - Milestone achievements
    """
    return kiosk_service.get_team_streaks(branch_id)


# ============================================================================
# CONFIGURATION ENDPOINTS (TARGETS, SAFETY TRACKING)
# ============================================================================

@router.get("/config/targets", response_model=ShopTargets)
def get_shop_targets(
    config_service: KioskConfigService = Depends(get_kiosk_config_service),
) -> ShopTargets:
    """
    Get shop-wide targets configuration.

    Returns default targets and branch-specific overrides.

    **Use this to view current targets before updating.**
    """
    return config_service.get_shop_targets()


@router.put("/config/targets", response_model=ShopTargets)
def update_shop_targets(
    targets: ShopTargets,
    config_service: KioskConfigService = Depends(get_kiosk_config_service),
) -> ShopTargets:
    """
    Update shop-wide targets configuration.

    **Example request body:**
    ```json
    {
      "default_targets": {
        "branch_id": "DEFAULT",
        "daily_vehicles_target": 18,
        "daily_hours_target": 100.0,
        "on_time_delivery_target_pct": 92.0,
        "tech_daily_hours_target": 8.5,
        "tech_efficiency_target_pct": 105.0,
        "quote_conversion_target_pct": 75.0,
        "avg_approval_time_target_hours": 20.0
      },
      "branch_overrides": {
        "140": {
          "branch_id": "140",
          "daily_vehicles_target": 25,
          "daily_hours_target": 120.0,
          ...
        }
      }
    }
    ```
    """
    config_service.save_shop_targets(targets)
    return targets


@router.get("/config/targets/{branch_id}", response_model=BranchTargets)
def get_branch_targets(
    branch_id: str,
    config_service: KioskConfigService = Depends(get_kiosk_config_service),
) -> BranchTargets:
    """
    Get targets for a specific branch.

    Returns branch-specific overrides if set, otherwise returns defaults.
    """
    return config_service.get_branch_targets(branch_id)


@router.put("/config/targets/{branch_id}", response_model=BranchTargets)
def update_branch_targets(
    branch_id: str,
    targets: BranchTargets,
    config_service: KioskConfigService = Depends(get_kiosk_config_service),
) -> BranchTargets:
    """
    Update targets for a specific branch.

    **Example request body:**
    ```json
    {
      "branch_id": "140",
      "daily_vehicles_target": 20,
      "daily_hours_target": 90.0,
      "on_time_delivery_target_pct": 95.0,
      "tech_daily_hours_target": 9.0,
      "tech_efficiency_target_pct": 110.0,
      "quote_conversion_target_pct": 80.0,
      "avg_approval_time_target_hours": 18.0
    }
    ```
    """
    targets.branch_id = branch_id  # Ensure consistency
    config_service.update_branch_targets(branch_id, targets)
    return targets


@router.get("/config/safety", response_model=SafetyMetrics)
def get_safety_metrics(
    branch_id: Optional[str] = Query(default=None, description="Filter by branch ID"),
    config_service: KioskConfigService = Depends(get_kiosk_config_service),
) -> SafetyMetrics:
    """
    Get safety metrics (streaks, incidents).

    Automatically updates streak calculations based on current date.
    """
    return config_service.update_safety_streaks(branch_id)


@router.post("/config/safety/incident")
def record_safety_incident(
    branch_id: Optional[str] = Query(default=None, description="Branch ID"),
    incident_date: Optional[date] = Query(default=None, description="Date of incident (default: today)"),
    config_service: KioskConfigService = Depends(get_kiosk_config_service),
) -> SafetyMetrics:
    """
    Record a safety incident and reset streak.

    **This will:**
    - Set last incident date
    - Reset days since last incident to 0
    - Reset milestone achievements

    Use this when a safety incident occurs.
    """
    return config_service.record_safety_incident(branch_id, incident_date)


@router.post("/config/safety/comeback")
def record_comeback(
    branch_id: Optional[str] = Query(default=None, description="Branch ID"),
    comeback_date: Optional[date] = Query(default=None, description="Date of comeback (default: today)"),
    config_service: KioskConfigService = Depends(get_kiosk_config_service),
) -> SafetyMetrics:
    """
    Record a comeback/rework and reset streak.

    **This will:**
    - Set last comeback date
    - Reset comeback-free days to 0

    Use this when a customer returns with a problem related to recent work.
    """
    return config_service.record_comeback(branch_id, comeback_date)


@router.post("/config/tech-streak/{emp_id}")
def update_tech_efficiency_streak(
    emp_id: str,
    met_target: bool = Query(..., description="Did the tech meet 100% efficiency today?"),
    check_date: Optional[date] = Query(default=None, description="Date to update (default: today)"),
    config_service: KioskConfigService = Depends(get_kiosk_config_service),
) -> dict:
    """
    Update a tech's efficiency streak.

    **Parameters:**
    - `met_target`: True if tech met or exceeded 100% efficiency today
    - `check_date`: Optional date (defaults to today)

    **Returns:**
    - Current streak count

    **Example:**
    ```
    POST /api/v1/kiosk/config/tech-streak/EMP001?met_target=true
    ```

    **Use case:** Call this at end of day to update each tech's streak based on their daily performance.
    """
    streak_count = config_service.update_tech_streak(emp_id, met_target, check_date)
    return {
        "emp_id": emp_id,
        "efficiency_streak_days": streak_count,
        "check_date": (check_date or date.today()).isoformat(),
    }


# ============================================================================
# CACHE MANAGEMENT ENDPOINTS
# ============================================================================

@router.get("/cache/stats")
def get_cache_stats(
    cache_service: KioskCacheService = Depends(get_kiosk_cache_service),
) -> dict:
    """
    Get cache statistics.

    Shows all cached entries, their age, and TTL settings.
    """
    return cache_service.get_stats()


@router.post("/cache/invalidate")
def invalidate_cache(
    branch_id: Optional[str] = Query(default=None, description="Branch ID to invalidate (leave empty for all)"),
    cached_service: CachedKioskService = Depends(get_cached_kiosk_service),
) -> dict:
    """
    Manually invalidate kiosk cache.

    **Parameters:**
    - `branch_id`: If provided, only invalidates cache for that branch. If empty, invalidates all.

    **Use case:** Force refresh after data updates (e.g., after completing a job, updating targets)
    """
    if branch_id:
        cached_service.invalidate_branch(branch_id)
        return {"status": "success", "message": f"Cache invalidated for branch {branch_id}"}
    else:
        cached_service.invalidate_all()
        return {"status": "success", "message": "All kiosk cache invalidated"}

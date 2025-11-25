# app/schemas/kiosk.py
"""
Schemas for kiosk dashboard displays

These schemas support large-screen, always-on dashboards for:
- Shop floor (technician view)
- Service desk (writer/advisor view)
- Management overview
"""
from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import Optional


# ============================================================================
# TARGETS & GOALS CONFIGURATION
# ============================================================================

class BranchTargets(BaseModel):
    """Daily/monthly targets for a branch"""
    branch_id: str

    # Daily targets
    daily_vehicles_target: int = Field(default=15, description="Target vehicles completed per day")
    daily_hours_target: float = Field(default=80.0, description="Target billable hours per day")
    on_time_delivery_target_pct: float = Field(default=90.0, description="Target on-time delivery percentage")

    # Tech targets
    tech_daily_hours_target: float = Field(default=8.0, description="Target billable hours per tech per day")
    tech_efficiency_target_pct: float = Field(default=100.0, description="Target efficiency percentage")

    # Service writer targets
    quote_conversion_target_pct: float = Field(default=70.0, description="Target quote-to-approval rate")
    avg_approval_time_target_hours: float = Field(default=24.0, description="Target hours to get customer approval")


class ShopTargets(BaseModel):
    """Shop-wide targets (applies to all branches if no branch-specific target)"""
    default_targets: BranchTargets
    branch_overrides: dict[str, BranchTargets] = Field(default_factory=dict)


class SafetyMetrics(BaseModel):
    """Safety and quality streak tracking"""
    days_since_last_incident: int = 0
    last_incident_date: Optional[date] = None
    comeback_free_days: int = 0
    last_comeback_date: Optional[date] = None

    # Milestone markers
    safety_milestone_30: bool = False
    safety_milestone_60: bool = False
    safety_milestone_90: bool = False


# ============================================================================
# SHOP-WIDE PERFORMANCE (SCOREBOARD)
# ============================================================================

class ShopPerformanceMetrics(BaseModel):
    """High-level shop performance metrics"""
    branch_id: Optional[str] = None
    as_of: datetime

    # Vehicles
    vehicles_completed_today: int = 0
    vehicles_target_today: int = 15
    vehicles_completion_pct: float = 0.0

    # Hours
    billable_hours_today: float = 0.0
    hours_target_today: float = 80.0
    hours_completion_pct: float = 0.0

    # On-time delivery
    jobs_completed_today: int = 0
    jobs_on_time_today: int = 0
    on_time_delivery_pct: float = 0.0
    on_time_target_pct: float = 90.0

    # Backlog
    jobs_in_queue: int = 0
    hours_in_queue: float = 0.0
    jobs_past_due: int = 0

    # Active workforce
    techs_clocked_in: int = 0
    techs_at_target: int = 0  # At or above 100% efficiency today


# ============================================================================
# TECHNICIAN VIEW (GRID OF TILES)
# ============================================================================

class TechnicianCurrentJob(BaseModel):
    """Current job a tech is working on"""
    sls_id: str
    ops_id: int
    item_id: int
    description: Optional[str] = None
    customer_name: Optional[str] = None
    vehicle_info: Optional[str] = None
    status_label: Optional[str] = None  # e.g., "Diagnosing", "Reassembly", "QC"
    hours_on_task: float = 0.0  # Time since punch-in
    hours_estimated: float = 0.0  # hrs_flat for this task


class TechnicianQueuedJob(BaseModel):
    """Job waiting in a tech's queue"""
    sls_id: str
    ops_id: int
    description: Optional[str] = None
    customer_name: Optional[str] = None
    vehicle_info: Optional[str] = None
    estimated_hours: float = 0.0
    priority: int = 0  # Lower = higher priority
    complaint: Optional[str] = None  # Customer complaint/concern from operation


class TechnicianJobProgress(BaseModel):
    """Progress on a specific job this week"""
    sls_id: str
    ops_id: int
    description: Optional[str] = None
    complaint: Optional[str] = None
    customer_name: Optional[str] = None
    vehicle_info: Optional[str] = None
    hrs_flat: float = 0.0  # Estimated hours (container)
    hrs_actual: float = 0.0  # Actual hours worked (fill)
    total_punches: int = 0  # Number of times punched into this job
    is_complete: bool = False  # Checkmark = job is complete and invoiced
    date_started: Optional[date] = None
    date_completed: Optional[date] = None

    # Progress bar percentages for frontend
    progress_blue_pct: float = 0.0  # Blue bar: 0-100% (actual/flat, capped at 100%)
    progress_red_pct: float = 0.0   # Red bar: 0-100% (overage, 0% at flat, 100% at 2x flat)


class TechnicianDayStats(BaseModel):
    """Stats for a single day"""
    date: date
    hours_clocked: float = 0.0
    hours_billed: float = 0.0
    hours_on_jobs: float = 0.0  # Time punched into specific jobs (Shop-Floor punches)
    non_job_time: float = 0.0  # Idle time = hours_clocked - hours_on_jobs
    efficiency_pct: float = 0.0


class TechnicianDailyStats(BaseModel):
    """Daily stats for one technician"""
    emp_id: str
    emp_name: str
    branch_id: str

    # Today's performance
    hours_billable_today: float = 0.0
    hours_target_today: float = 8.0
    hours_completion_pct: float = 0.0

    # Jobs
    jobs_completed_today: int = 0

    # Efficiency (billable hours / clocked hours)
    hours_clocked_today: float = 0.0
    efficiency_pct: float = 0.0

    # Current status
    is_clocked_in: bool = False
    current_job: Optional[TechnicianCurrentJob] = None

    # Queue
    queued_jobs: list[TechnicianQueuedJob] = Field(default_factory=list)
    queued_jobs_count: int = 0
    queued_hours_estimate: float = 0.0

    # Streaks & badges
    efficiency_streak_days: int = 0  # Days in a row at/above 100%
    at_target_today: bool = False  # Currently at or above 100% efficiency

    # Weekly data (last 7 days)
    week_stats: list[TechnicianDayStats] = Field(default_factory=list)

    # Weekly job progress (jobs worked on this week)
    week_jobs: list[TechnicianJobProgress] = Field(default_factory=list)

    # Tech metrics
    jobs_completed_this_week: int = 0
    avg_job_completion_pct: float = 0.0  # Average progress on all jobs
    speed_rating: float = 0.0  # hrs_flat / hrs_actual (>1 = faster than estimate)

    # Trend metrics (comparing this week to last week)
    efficiency_trend: float = 0.0  # % change in efficiency week-over-week
    hours_billed_trend: float = 0.0  # % change in hours billed week-over-week
    jobs_completed_trend: float = 0.0  # % change in jobs completed week-over-week
    avg_efficiency_last_7_days: float = 0.0  # Average efficiency over last 7 days
    best_day_efficiency: float = 0.0  # Best single day efficiency this week
    best_day_date: Optional[date] = None  # Date of best efficiency day

    # Power metrics (make these pop!)
    total_hours_billed_this_week: float = 0.0  # Total billable hours this week
    total_hours_clocked_this_week: float = 0.0  # Total clocked hours this week
    days_worked_this_week: int = 0  # Number of days actually worked
    avg_daily_efficiency: float = 0.0  # Average daily efficiency for days worked
    consistency_score: float = 0.0  # How consistent (std dev of daily efficiency, inverted to 0-100)
    improvement_rate: float = 0.0  # Slope of efficiency over the week (improving vs declining)
    jobs_in_progress: int = 0  # Number of jobs currently being worked on
    avg_job_time: float = 0.0  # Average time spent per job (in hours)
    fastest_job_time: float = 0.0  # Fastest job completed this week (hours)
    comeback_rate: float = 0.0  # % of jobs that came back (need rework)


class TechnicianGridView(BaseModel):
    """Grid of all technicians for display"""
    branch_id: Optional[str] = None
    as_of: datetime
    technicians: list[TechnicianDailyStats] = Field(default_factory=list)

    # Summary stats
    total_techs: int = 0
    techs_at_target: int = 0
    avg_efficiency: float = 0.0

    # Pagination support (for departments with 15+ techs)
    page: int = 1  # Current page number
    page_size: int = 12  # Techs per page (3 cols x 4 rows = 12)
    total_pages: int = 1  # Total number of pages
    has_more: bool = False  # Are there more pages?


# ============================================================================
# SERVICE WRITER / ADVISOR METRICS
# ============================================================================

class ServiceWriterMetrics(BaseModel):
    """Metrics for service writers/advisors"""
    branch_id: Optional[str] = None
    emp_id: Optional[str] = None
    emp_name: Optional[str] = None
    as_of: datetime

    # Quotes
    quotes_created_today: int = 0
    quotes_approved_today: int = 0
    quotes_pending: int = 0

    # Conversion
    quote_approval_rate_pct: float = 0.0  # Last 30 days
    target_approval_rate_pct: float = 70.0

    # Timing
    avg_approval_time_hours: float = 0.0  # Average time from quote to approval
    target_approval_time_hours: float = 24.0

    # Waiting on customer
    jobs_waiting_customer: int = 0
    avg_wait_age_hours: float = 0.0
    jobs_waiting_over_24h: int = 0

    # On-time promise
    jobs_delivered_today: int = 0
    jobs_on_time_today: int = 0
    on_time_promise_pct: float = 0.0
    target_on_time_pct: float = 90.0


class ServiceWritersSummary(BaseModel):
    """Summary of all service writers"""
    branch_id: Optional[str] = None
    as_of: datetime
    writers: list[ServiceWriterMetrics] = Field(default_factory=list)

    # Shop-wide writer metrics
    total_quotes_today: int = 0
    total_approved_today: int = 0
    shop_approval_rate: float = 0.0
    shop_on_time_rate: float = 0.0


# ============================================================================
# QUALITY & SAFETY METRICS
# ============================================================================

class QualityMetrics(BaseModel):
    """Quality and safety tracking"""
    branch_id: Optional[str] = None
    as_of: datetime

    # Comeback rate (rolling 30 days)
    jobs_completed_30d: int = 0
    comebacks_30d: int = 0
    comeback_rate_pct: float = 0.0

    # First-time-fix rate (rolling 30 days)
    first_time_fix_rate_pct: float = 0.0

    # Safety
    days_since_last_incident: int = 0
    last_incident_date: Optional[date] = None
    safety_milestone_30: bool = False
    safety_milestone_60: bool = False
    safety_milestone_90: bool = False

    # Comeback-free streak
    comeback_free_days: int = 0
    last_comeback_date: Optional[date] = None


# ============================================================================
# BLOCKERS & FLOW
# ============================================================================

class JobBlocker(BaseModel):
    """A job that's blocked"""
    sls_id: str
    customer_name: Optional[str] = None
    vehicle_info: Optional[str] = None
    blocked_reason: str  # "Waiting on Parts", "Waiting on Customer", etc.
    blocked_since: Optional[datetime] = None
    blocked_hours: float = 0.0
    estimated_hours: float = 0.0
    blocked_by: Optional[str] = None  # Who/what is blocking


class FlowMetrics(BaseModel):
    """Job flow and blocker tracking"""
    branch_id: Optional[str] = None
    as_of: datetime

    # Status buckets
    jobs_in_progress: int = 0
    jobs_ready_to_repair: int = 0  # Assigned but not started
    jobs_waiting_parts: int = 0
    jobs_waiting_customer: int = 0
    jobs_waiting_assignment: int = 0
    jobs_ready_pickup: int = 0

    # Blockers detail
    blocked_jobs: list[JobBlocker] = Field(default_factory=list)
    total_blocked_hours: float = 0.0

    # Parts-specific
    jobs_parts_not_ordered: int = 0
    jobs_parts_ordered: int = 0


# ============================================================================
# MOTIVATIONAL / GAMIFICATION
# ============================================================================

class DailyMission(BaseModel):
    """Daily goal/mission for the team"""
    mission_date: date
    branch_id: Optional[str] = None

    # Mission statement
    mission_title: str = "Complete today's goals"
    mission_description: str = "Finish 15 vehicles and reach 90% on-time delivery"

    # Progress tracking
    goal_vehicles: int = 15
    actual_vehicles: int = 0

    goal_on_time_pct: float = 90.0
    actual_on_time_pct: float = 0.0

    goal_hours: float = 80.0
    actual_hours: float = 0.0

    # Overall progress (0-100)
    overall_progress_pct: float = 0.0
    is_completed: bool = False


class TeamStreaks(BaseModel):
    """Team-wide streaks and achievements"""
    branch_id: Optional[str] = None
    as_of: datetime

    # Active streaks
    techs_at_target: int = 0
    total_active_techs: int = 0
    team_efficiency_pct: float = 0.0

    # Quality streaks
    comeback_free_days: int = 0
    safety_incident_free_days: int = 0

    # Milestones
    comeback_milestone_30: bool = False
    comeback_milestone_60: bool = False
    comeback_milestone_90: bool = False

    safety_milestone_30: bool = False
    safety_milestone_60: bool = False
    safety_milestone_90: bool = False


class MostImproved(BaseModel):
    """Most improved tech this week"""
    emp_id: str
    emp_name: str

    efficiency_last_week: float = 0.0
    efficiency_this_week: float = 0.0
    improvement_pct: float = 0.0


# ============================================================================
# COMBINED DASHBOARD VIEWS
# ============================================================================

class ShopFloorDashboard(BaseModel):
    """Complete shop floor dashboard (technician-focused)"""
    branch_id: Optional[str] = None
    as_of: datetime

    # Top scoreboard
    shop_performance: ShopPerformanceMetrics

    # Tech grid
    technician_grid: TechnicianGridView

    # Motivational elements
    daily_mission: DailyMission
    team_streaks: TeamStreaks
    most_improved: Optional[MostImproved] = None


class ServiceDeskDashboard(BaseModel):
    """Service desk dashboard (writer/advisor-focused)"""
    branch_id: Optional[str] = None
    as_of: datetime

    # Writer metrics
    writer_metrics: ServiceWritersSummary

    # Quality
    quality_metrics: QualityMetrics

    # Flow & blockers
    flow_metrics: FlowMetrics

    # Shop overview
    shop_performance: ShopPerformanceMetrics


class ManagementDashboard(BaseModel):
    """Executive/management dashboard (high-level overview)"""
    branch_id: Optional[str] = None
    as_of: datetime

    # Performance
    shop_performance: ShopPerformanceMetrics

    # Quality
    quality_metrics: QualityMetrics

    # Team
    team_streaks: TeamStreaks

    # Flow
    flow_metrics: FlowMetrics

    # Writers
    writer_summary: ServiceWritersSummary

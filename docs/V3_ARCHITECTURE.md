# ExcedeBackend v3.0 - Clean Rebuild Architecture

**Date:** March 18, 2026
**Vision:** Production-grade backend with PostgreSQL, async workers, and 100x performance
**Timeline:** 4 weeks to production

---

## Design Principles

1. **Database-First:** PostgreSQL as source of truth, not Excede API
2. **Async Everything:** Non-blocking I/O, background workers
3. **Single Responsibility:** Each service does ONE thing well
4. **Observability:** Metrics, logs, traces built-in from day 1
5. **Type Safety:** Full Pydantic models, SQL Alchemy 2.0 async
6. **Testability:** 80%+ test coverage, integration tests
7. **Developer Experience:** Hot reload, migrations, seed data

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         FRONTEND LAYER                          │
│  (excede-kiosk-v2, mobile apps, dashboards)                    │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/WebSocket
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                       API GATEWAY                               │
│  FastAPI + Uvicorn (async, ASGI)                              │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ REST API     │  │ GraphQL API  │  │  WebSocket   │         │
│  │ /api/v1/*    │  │ /graphql     │  │  /ws/*       │         │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘         │
│         └──────────────────┼──────────────────┘                │
│                            │                                     │
│  ┌─────────────────────────▼──────────────────────────┐        │
│  │            SERVICE LAYER (Business Logic)          │        │
│  │                                                     │        │
│  │  • AnalyticsService    • KioskService             │        │
│  │  • MetaService         • ReportService            │        │
│  │  • WorkerService       • NotificationService      │        │
│  └─────────────────────────┬──────────────────────────┘        │
└────────────────────────────┼─────────────────────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ PostgreSQL   │    │   Redis      │    │  Excede API  │
│              │    │              │    │  (External)  │
│ • Tables     │    │ • Cache      │    │              │
│ • Indexes    │    │ • Sessions   │    │ Read-only    │
│ • Views      │    │ • Queue      │    │ sync source  │
└──────────────┘    └──────────────┘    └──────────────┘
        ▲                    ▲                    ▲
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
┌────────────────────────────┼─────────────────────────────────────┐
│                   BACKGROUND WORKERS                             │
│  Celery + Redis Broker                                          │
│                                                                   │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐ │
│  │ SyncWorker      │  │ ReportWorker    │  │ CleanupWorker   │ │
│  │ (every 5min)    │  │ (scheduled)     │  │ (daily)         │ │
│  │                 │  │                 │  │                 │ │
│  │ • Fetch from    │  │ • Generate PDFs │  │ • Archive old   │ │
│  │   Excede API    │  │ • Send emails   │  │   data          │ │
│  │ • Upsert to DB  │  │ • Update cache  │  │ • Vacuum DB     │ │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘ │
└──────────────────────────────────────────────────────────────────┘
```

---

## Database Schema

### Core Tables

```sql
-- ==============================================================================
-- SERVICE ORDERS (Main fact table)
-- ==============================================================================
CREATE TABLE service_orders (
    -- Primary key
    id VARCHAR(50) PRIMARY KEY,

    -- Dimensions
    brn_id VARCHAR(10) NOT NULL,
    sls_typ_id VARCHAR(20),
    emp_id VARCHAR(20),  -- Service writer
    cus_id VARCHAR(50),
    vin_id VARCHAR(50),

    -- Dates
    date_created TIMESTAMP,
    date_promised TIMESTAMP,
    date_invoice TIMESTAMP,
    date_closed TIMESTAMP,

    -- Status
    status_code VARCHAR(20),
    estimate BOOLEAN DEFAULT FALSE,

    -- Revenue (amounts)
    amt_labor DECIMAL(10,2) DEFAULT 0,
    amt_parts DECIMAL(10,2) DEFAULT 0,
    amt_sublet DECIMAL(10,2) DEFAULT 0,
    amt_misc DECIMAL(10,2) DEFAULT 0,
    amt_supplies DECIMAL(10,2) DEFAULT 0,
    amt_diagnostic DECIMAL(10,2) DEFAULT 0,
    amt_subtotal DECIMAL(10,2) DEFAULT 0,
    amt_tax DECIMAL(10,2) DEFAULT 0,
    amt_total DECIMAL(10,2) DEFAULT 0,

    -- Costs
    amt_cost_parts DECIMAL(10,2) DEFAULT 0,
    amt_cost_sublet DECIMAL(10,2) DEFAULT 0,
    amt_cost_misc DECIMAL(10,2) DEFAULT 0,
    amt_cost_total DECIMAL(10,2) DEFAULT 0,

    -- Metadata
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    synced_at TIMESTAMP DEFAULT NOW(),

    -- Indexes
    CONSTRAINT fk_branch FOREIGN KEY (brn_id) REFERENCES branches(id),
    CONSTRAINT fk_employee FOREIGN KEY (emp_id) REFERENCES employees(id)
);

-- Performance indexes
CREATE INDEX idx_so_branch_invoice ON service_orders(brn_id, date_invoice);
CREATE INDEX idx_so_date_invoice ON service_orders(date_invoice DESC);
CREATE INDEX idx_so_branch_created ON service_orders(brn_id, date_created);
CREATE INDEX idx_so_status ON service_orders(status_code);
CREATE INDEX idx_so_synced ON service_orders(synced_at DESC);

-- ==============================================================================
-- SERVICE ORDER OPERATIONS (Labor detail)
-- ==============================================================================
CREATE TABLE service_order_operations (
    id SERIAL PRIMARY KEY,
    service_order_id VARCHAR(50) NOT NULL REFERENCES service_orders(id) ON DELETE CASCADE,

    -- Operation details
    line_num INTEGER,
    op_code VARCHAR(50),
    op_description TEXT,

    -- Employee (technician)
    emp_id VARCHAR(20),
    emp_name VARCHAR(100),

    -- Labor hours
    hours_sold DECIMAL(6,2) DEFAULT 0,
    hours_actual DECIMAL(6,2) DEFAULT 0,
    hours_flat_rate DECIMAL(6,2) DEFAULT 0,

    -- Labor revenue
    labor_rate DECIMAL(10,2) DEFAULT 0,
    labor_amount DECIMAL(10,2) DEFAULT 0,

    -- Flags
    warranty BOOLEAN DEFAULT FALSE,
    internal BOOLEAN DEFAULT FALSE,

    -- Metadata
    created_at TIMESTAMP DEFAULT NOW(),
    synced_at TIMESTAMP DEFAULT NOW(),

    CONSTRAINT fk_employee FOREIGN KEY (emp_id) REFERENCES employees(id)
);

CREATE INDEX idx_ops_service_order ON service_order_operations(service_order_id);
CREATE INDEX idx_ops_employee ON service_order_operations(emp_id);

-- ==============================================================================
-- SERVICE ORDER ITEMS (Parts detail)
-- ==============================================================================
CREATE TABLE service_order_items (
    id SERIAL PRIMARY KEY,
    service_order_id VARCHAR(50) NOT NULL REFERENCES service_orders(id) ON DELETE CASCADE,

    -- Item details
    line_num INTEGER,
    part_number VARCHAR(100),
    description TEXT,

    -- Quantities
    qty_ordered DECIMAL(8,2) DEFAULT 0,
    qty_allocated DECIMAL(8,2) DEFAULT 0,
    qty_shipped DECIMAL(8,2) DEFAULT 0,

    -- Pricing
    unit_price DECIMAL(10,2) DEFAULT 0,
    unit_cost DECIMAL(10,2) DEFAULT 0,
    total_price DECIMAL(10,2) DEFAULT 0,
    total_cost DECIMAL(10,2) DEFAULT 0,

    -- Metadata
    created_at TIMESTAMP DEFAULT NOW(),
    synced_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_items_service_order ON service_order_items(service_order_id);
CREATE INDEX idx_items_part_number ON service_order_items(part_number);

-- ==============================================================================
-- DIMENSION TABLES (Metadata)
-- ==============================================================================

CREATE TABLE branches (
    id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(200),
    active BOOLEAN DEFAULT TRUE,

    -- Goals (denormalized for fast access)
    weekly_labor_break_even DECIMAL(10,2),
    weekly_labor_goal DECIMAL(10,2),
    weekly_total_break_even DECIMAL(10,2),
    weekly_total_goal DECIMAL(10,2),

    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE employees (
    id VARCHAR(20) PRIMARY KEY,
    brn_id VARCHAR(10) REFERENCES branches(id),
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    full_name VARCHAR(100),
    title VARCHAR(50),
    active BOOLEAN DEFAULT TRUE,

    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_emp_branch ON employees(brn_id);
CREATE INDEX idx_emp_active ON employees(active);

-- ==============================================================================
-- MATERIALIZED VIEWS (Pre-computed aggregates)
-- ==============================================================================

-- Daily branch analytics (refreshed every 5 minutes)
CREATE MATERIALIZED VIEW mv_daily_branch_analytics AS
SELECT
    brn_id,
    date_invoice::date AS invoice_date,
    COUNT(*) AS order_count,
    SUM(amt_labor) AS labor_revenue,
    SUM(amt_parts) AS parts_revenue,
    SUM(amt_subtotal) AS total_revenue,
    SUM(amt_cost_total) AS total_cost,
    SUM(amt_subtotal - amt_cost_total) AS total_profit,
    MIN(date_invoice) AS first_order_time,
    MAX(date_invoice) AS last_order_time
FROM service_orders
WHERE date_invoice IS NOT NULL
  AND estimate = FALSE
GROUP BY brn_id, date_invoice::date;

CREATE UNIQUE INDEX idx_mv_daily_branch ON mv_daily_branch_analytics(brn_id, invoice_date DESC);

-- Weekly branch analytics (refreshed every 5 minutes)
CREATE MATERIALIZED VIEW mv_weekly_branch_analytics AS
SELECT
    brn_id,
    DATE_TRUNC('week', date_invoice) AS week_start,
    COUNT(*) AS order_count,
    SUM(amt_labor) AS labor_revenue,
    SUM(amt_parts) AS parts_revenue,
    SUM(amt_subtotal) AS total_revenue,
    SUM(amt_cost_total) AS total_cost,
    SUM(amt_subtotal - amt_cost_total) AS total_profit
FROM service_orders
WHERE date_invoice IS NOT NULL
  AND estimate = FALSE
GROUP BY brn_id, DATE_TRUNC('week', date_invoice);

CREATE UNIQUE INDEX idx_mv_weekly_branch ON mv_weekly_branch_analytics(brn_id, week_start DESC);

-- ==============================================================================
-- FUNCTIONS (Database logic)
-- ==============================================================================

-- Update updated_at timestamp automatically
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Apply to all tables with updated_at
CREATE TRIGGER update_service_orders_updated_at BEFORE UPDATE ON service_orders
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_branches_updated_at BEFORE UPDATE ON branches
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_employees_updated_at BEFORE UPDATE ON employees
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
```

---

## API Design

### REST API Endpoints (v1)

```python
# Analytics
GET  /api/v1/analytics/branches/{branch_id}/daily?start_date&end_date
GET  /api/v1/analytics/branches/{branch_id}/weekly?weeks_back=13
GET  /api/v1/analytics/branches/{branch_id}/monthly?months_back=6
GET  /api/v1/analytics/multi-branch?branch_ids=120,130,140&period=week

# Service Orders
GET  /api/v1/service-orders?branch_id&date_from&date_to&status
GET  /api/v1/service-orders/{order_id}
GET  /api/v1/service-orders/{order_id}/operations
GET  /api/v1/service-orders/{order_id}/items

# Kiosk (optimized endpoints for displays)
GET  /api/v1/kiosk/branches/{branch_id}/shop-floor
GET  /api/v1/kiosk/branches/{branch_id}/service-desk
GET  /api/v1/kiosk/branches/{branch_id}/management

# Meta (fast lookups, heavily cached)
GET  /api/v1/meta/branches
GET  /api/v1/meta/employees?branch_id
GET  /api/v1/meta/lookups/{type}

# Admin (worker management)
GET  /api/v1/admin/sync-status
POST /api/v1/admin/sync-trigger?branch_id
GET  /api/v1/admin/health
GET  /api/v1/admin/metrics
```

### WebSocket API (Real-time updates)

```python
WS /ws/kiosk/{branch_id}
# Pushes updates when data changes
# Frontend subscribes, receives push notifications

WS /ws/notifications
# System-wide notifications (sync failures, etc.)
```

---

## Service Layer

### AnalyticsService
```python
class AnalyticsService:
    """Fast analytics queries using PostgreSQL and materialized views."""

    async def get_daily_analytics(self, branch_id, start_date, end_date):
        # Query mv_daily_branch_analytics (instant!)
        pass

    async def get_weekly_analytics(self, branch_id, weeks_back):
        # Query mv_weekly_branch_analytics (instant!)
        pass

    async def get_multi_branch_comparison(self, branch_ids, period):
        # Single SQL query across branches
        pass
```

### SyncService
```python
class SyncService:
    """Syncs data from Excede API to PostgreSQL."""

    async def sync_service_orders(self, branch_id, start_date, end_date):
        # 1. Fetch from Excede API (optimized, single call)
        # 2. Upsert to database (bulk insert, conflict handling)
        # 3. Refresh materialized views
        # 4. Invalidate cache
        # 5. Send WebSocket updates
        pass

    async def sync_incremental(self, branch_id):
        # Only fetch orders updated since last sync
        pass
```

---

## Background Workers

### Celery Tasks

```python
# celery_tasks.py

@celery.task
def sync_all_branches():
    """Run every 5 minutes - sync all branches."""
    for branch in get_active_branches():
        sync_branch_incremental.delay(branch.id)

@celery.task
def sync_branch_incremental(branch_id: str):
    """Incremental sync for one branch."""
    # Fetch only orders updated since last_synced_at
    # Much faster than full sync
    pass

@celery.task
def refresh_materialized_views():
    """Refresh all MVs - run after syncs."""
    db.execute("REFRESH MATERIALIZED VIEW CONCURRENTLY mv_daily_branch_analytics")
    db.execute("REFRESH MATERIALIZED VIEW CONCURRENTLY mv_weekly_branch_analytics")

@celery.task
def cleanup_old_data():
    """Archive data older than 2 years."""
    # Move to cold storage or delete
    pass

@celery.task
def generate_scheduled_reports():
    """Generate and email weekly reports."""
    pass
```

### Celery Beat Schedule

```python
CELERYBEAT_SCHEDULE = {
    'sync-all-branches': {
        'task': 'sync_all_branches',
        'schedule': crontab(minute='*/5'),  # Every 5 minutes
    },
    'refresh-mvs': {
        'task': 'refresh_materialized_views',
        'schedule': crontab(minute='*/5'),  # After syncs
    },
    'cleanup-old-data': {
        'task': 'cleanup_old_data',
        'schedule': crontab(hour=3, minute=0),  # 3 AM daily
    },
    'weekly-reports': {
        'task': 'generate_scheduled_reports',
        'schedule': crontab(day_of_week=1, hour=7, minute=0),  # Monday 7 AM
    },
}
```

---

## Technology Stack

```yaml
# Core Framework
FastAPI: 0.110+
Pydantic: 2.6+
Python: 3.11+

# Database
PostgreSQL: 15+
SQLAlchemy: 2.0+ (async)
Alembic: 1.13+
asyncpg: 0.29+ (Postgres driver)

# HTTP Client
httpx: 0.27+ (async)
aiohttp: 3.9+ (alternative)

# Background Jobs
Celery: 5.3+
Redis: 7.2+ (broker + result backend)

# Caching
redis-py: 5.0+
aiocache: 0.12+

# Observability
structlog: 24.1+ (structured logging)
prometheus-client: 0.20+
sentry-sdk: 1.40+
opentelemetry: 1.23+

# Testing
pytest: 8.0+
pytest-asyncio: 0.23+
pytest-mock: 3.12+
factory-boy: 3.3+
faker: 24.0+

# Development
uvicorn: 0.27+ (ASGI server)
ruff: 0.3+ (linter/formatter)
mypy: 1.9+ (type checking)
pre-commit: 3.6+
```

---

## Performance Targets

### API Response Times (95th percentile)
```
GET /analytics/branch/weekly    <  50ms
GET /kiosk/shop-floor           < 100ms
GET /service-orders (list)      < 200ms
POST /admin/sync-trigger        < 100ms
```

### Throughput
```
Concurrent requests:  500+
Requests per second:  1000+
Database connections: 50 pool
Worker processes:     4-8
```

### Sync Performance
```
Sync all branches:     < 2 minutes
Sync single branch:    < 5 seconds
MV refresh:            < 1 second
Data latency:          < 5 minutes
```

---

## Migration Plan

See `docs/V3_MIGRATION_PLAN.md` for detailed 4-week roadmap.

**Summary:**
- Week 1: Database setup, schema, migrations
- Week 2: Core services, async API layer
- Week 3: Background workers, WebSocket
- Week 4: Testing, optimization, deployment

---

## Questions / Decisions Needed

1. **Database hosting:** Self-hosted PostgreSQL or managed (AWS RDS, Azure, Supabase)?
2. **Redis hosting:** Self-hosted or managed?
3. **Deployment:** Docker Compose, Kubernetes, or traditional VPS?
4. **Monitoring:** Self-hosted Grafana or cloud (Datadog, New Relic)?
5. **Data retention:** How long to keep historical service orders?

Let's discuss and finalize!

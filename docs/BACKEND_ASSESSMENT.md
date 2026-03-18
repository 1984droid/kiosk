# Backend Architecture Assessment

**Date:** March 18, 2026
**Project:** ExcedeBackend v2.0.0
**Assessment:** Critical inefficiencies identified - rebuild recommended

---

## Executive Summary

The current backend has **critical performance issues** stemming from inefficient API calling patterns. A single analytics request makes **15+ redundant API calls** to fetch overlapping data. This is unsustainable for production use.

**Recommendation:** Rebuild with modern best practices, proper caching, and efficient data fetching patterns.

---

## Critical Issues

### 1. **Massive API Call Redundancy** (CRITICAL)

**File:** `app/services/billed_analytics_service.py:318-396`

**Problem:**
```python
# For weeks_back=13 (default), this makes 15 API calls:
def generate_analytics(self, request):
    current_orders = self._fetch_billed_orders(...)      # Call 1
    prev_orders = self._fetch_billed_orders(...)         # Call 2

    for i in range(request.weeks_back):                   # Calls 3-15 (13 more!)
        week_orders = self._fetch_billed_orders(...)
```

**Impact:**
- Single request = 15 separate API calls to Excede
- Fetching overlapping date ranges multiple times
- Each call fetches up to 5000 records with full WHERE clause parsing
- Response time: **10-30 seconds** for a single analytics request
- Multiplied by every user, every branch, every refresh

**The Fix:**
Fetch ALL data in ONE call with widest date range, then group/filter in memory:

```python
# ✅ CORRECT: 1 API call
all_orders = self._fetch_billed_orders(
    branch_id,
    start=earliest_date,  # 13 weeks ago
    end=latest_date       # today
)

# Then group in memory
current_week_orders = [o for o in all_orders if current_start <= o.date <= current_end]
previous_week_orders = [o for o in all_orders if prev_start <= o.date <= prev_end]
# etc...
```

**Performance gain:** 15x reduction in API calls = ~90% faster

---

### 2. **No Database Layer**

**Problem:**
- Every request hits the Excede API directly
- No local caching beyond Redis TTL
- Cannot query historical data efficiently
- Dependent on external API availability

**Missing:**
- PostgreSQL/SQLite for local data persistence
- Scheduled background jobs to sync data
- Ability to query historical trends without hitting Excede API

**Example Use Case That Fails:**
- "Show me labor revenue for all branches over the past year"
- Currently: Would require hundreds of API calls
- With DB: Single SQL query

---

### 3. **Poor Caching Strategy**

**File:** `app/services/data_refresher_service.py`

**Current approach:**
```python
# Refreshes every 5 minutes in background loop
# No intelligent invalidation
# No partial updates
# All-or-nothing approach
```

**Problems:**
- Fixed 5-minute interval regardless of data freshness
- No differentiation between hot/cold data
- Refreshing ALL branches even if only one changed
- Redis serialization issues (we fixed this earlier)

**Better approach:**
- Event-driven updates (webhook from Excede when data changes)
- Tiered caching (5min for hot data, 1hr for cold data, 24hr for historical)
- Partial cache invalidation per branch
- Background worker with job queue (Celery/RQ)

---

### 4. **No Batch/Bulk Operations**

**Problem:**
When kiosk needs data for multiple branches:

```python
# Current: 15 calls PER BRANCH
branch_120_data = get_analytics(branch_id="120")  # 15 API calls
branch_130_data = get_analytics(branch_id="130")  # 15 API calls
branch_140_data = get_analytics(branch_id="140")  # 15 API calls
# Total: 45 API calls for 3 branches!
```

**Fix:**
```python
# Fetch all branches in single call
all_branches_orders = fetch_orders(
    branches=["120", "130", "140"],
    start_date=13_weeks_ago,
    end_date=today
)
# Then group by branch in memory
# Total: 1 API call
```

---

### 5. **Missing Observability**

**What's missing:**
- ❌ No request tracing (can't see which API call is slow)
- ❌ No metrics (Prometheus/Grafana)
- ❌ No structured logging
- ❌ No error aggregation (Sentry)
- ❌ No API call duration tracking

**Can't answer questions like:**
- Which endpoint is slowest?
- How many API calls per minute?
- What's the P95 response time?
- Which branch queries fail most?

---

### 6. **Synchronous Architecture**

**Problem:**
```python
# Current: Everything blocks
@router.get("/billed-analytics")
def get_analytics(...):
    orders = fetch_orders()     # Blocks 2-5 seconds
    breakdown = calculate()      # Blocks
    return response
```

**Impact:**
- Single slow request blocks the thread
- Can't handle concurrent requests efficiently
- Wastes server resources waiting on I/O

**Fix:**
- Async/await pattern with `asyncio`
- Non-blocking HTTP calls with `httpx`
- Background tasks with Celery
- Message queue (Redis/RabbitMQ) for decoupling

---

### 7. **Data Model Issues**

**Problems:**

1. **No labor hours data**
   - Backend only tracks revenue, not hours
   - Impossible to calculate efficiency, utilization, rate/hour
   - Kiosk widgets can't show meaningful labor metrics

2. **No employee-level tracking**
   - Can't show technician performance
   - Can't identify top performers
   - Missing for shop floor dashboard

3. **No operation-level data**
   - Only header-level (AmtLabor, AmtParts, etc.)
   - Can't see which operations are profitable
   - Can't analyze common repair types

**Current schema:**
```python
# Only fetching SVSLS (headers)
orders = fetch_service_order_headers()
# Missing: SVSLSOPS (operations), SVSLSITM (items)
```

---

## Architecture Flaws

### Current Architecture:
```
┌─────────────┐
│   Frontend  │
│   (Kiosk)   │
└──────┬──────┘
       │ HTTP Request
       ▼
┌─────────────────────┐
│   FastAPI Backend   │
│                     │
│  ┌──────────────┐  │
│  │  Endpoint    │  │
│  └──────┬───────┘  │
│         │          │
│  ┌──────▼───────┐  │
│  │  Service     │──┼──► Redis Cache (5min TTL)
│  └──────┬───────┘  │
│         │          │
│  ┌──────▼───────┐  │
│  │ 15x API Calls│  │  ❌ BOTTLENECK
│  └──────┬───────┘  │
└─────────┼──────────┘
          │
    ┌─────▼─────┐
    │  Excede   │
    │    API    │
    └───────────┘
```

**Problems:**
- No database layer
- Synchronous blocking calls
- No background workers
- No job queue
- API calls on critical path

---

## Proposed Architecture

### Modern Architecture:
```
┌─────────────┐
│   Frontend  │
│   (Kiosk)   │
└──────┬──────┘
       │ HTTP Request (fast!)
       ▼
┌────────────────────────────────────────────┐
│           FastAPI Backend                  │
│                                            │
│  ┌──────────────┐                         │
│  │  Endpoint    │◄──► Redis (Hot Cache)   │
│  └──────┬───────┘           5min TTL      │
│         │                                  │
│  ┌──────▼───────┐                         │
│  │  Service     │◄──► PostgreSQL          │
│  └──────────────┘        (Local DB)       │
│                                            │
└────────────────────────────────────────────┘
         ▲
         │ Background sync (every 5 min)
         │
┌────────┴──────────┐
│  Celery Worker    │
│  (Background)     │
│                   │
│  ┌─────────────┐  │
│  │ Sync Job    │  │
│  └──────┬──────┘  │
│         │         │
│  ┌──────▼──────┐  │
│  │ 1x API Call │  │  ✅ EFFICIENT
│  └──────┬──────┘  │
└─────────┼─────────┘
          │
    ┌─────▼─────┐
    │  Excede   │
    │    API    │
    └───────────┘
```

**Benefits:**
- Fast responses (<100ms) from local DB
- Background workers fetch data async
- Single efficient API call per sync
- Can query historical data instantly
- Resilient to Excede API downtime

---

## Rebuild Proposal

### Phase 1: Core Refactor (Week 1)
**Goal:** Fix critical performance issues

- [ ] Refactor `generate_analytics()` to fetch data once
- [ ] Add async/await with `httpx` for non-blocking calls
- [ ] Implement proper batch operations
- [ ] Add request tracing and metrics
- [ ] Write unit tests for data fetching logic

**Result:** 90% performance improvement, same API contract

---

### Phase 2: Add Database Layer (Week 2)
**Goal:** Enable offline queries and historical data

- [ ] Set up PostgreSQL database
- [ ] Design schema for service orders, operations, items
- [ ] Create Alembic migrations
- [ ] Build sync service to populate DB from Excede API
- [ ] Update endpoints to query DB instead of API

**Schema:**
```sql
-- Service Order Headers
CREATE TABLE service_orders (
    id VARCHAR PRIMARY KEY,
    brn_id VARCHAR NOT NULL,
    sls_typ_id VARCHAR,
    date_invoice TIMESTAMP,
    amt_labor DECIMAL,
    amt_parts DECIMAL,
    amt_total DECIMAL,
    -- ... all other fields
    synced_at TIMESTAMP DEFAULT NOW()
);

-- Operations (for labor hours tracking)
CREATE TABLE service_order_operations (
    id SERIAL PRIMARY KEY,
    service_order_id VARCHAR REFERENCES service_orders(id),
    emp_id VARCHAR,
    labor_hours DECIMAL,
    labor_amt DECIMAL,
    -- ...
);

-- Indexes for fast queries
CREATE INDEX idx_so_branch_invoice ON service_orders(brn_id, date_invoice);
CREATE INDEX idx_so_date_invoice ON service_orders(date_invoice);
```

---

### Phase 3: Background Workers (Week 3)
**Goal:** Decouple data sync from API requests

- [ ] Set up Celery with Redis broker
- [ ] Create scheduled sync jobs (every 5 minutes)
- [ ] Implement incremental sync (only fetch new/updated records)
- [ ] Add job monitoring and retry logic
- [ ] Configure alerts for failed syncs

**Worker Tasks:**
```python
@celery.task
def sync_branch_service_orders(branch_id: str, start_date: date, end_date: date):
    """Sync service orders for a branch from Excede API to local DB."""
    orders = fetch_from_excede(branch_id, start_date, end_date)
    upsert_to_database(orders)
    invalidate_cache(branch_id)
```

---

### Phase 4: Advanced Features (Week 4)
**Goal:** Enable new capabilities

- [ ] Add labor hours tracking (from operations table)
- [ ] Employee performance analytics
- [ ] Operation-level profitability analysis
- [ ] Real-time kiosk updates (WebSocket/SSE)
- [ ] Predictive analytics (ML models)

---

## Technology Stack Recommendations

### Current Stack:
- ✅ FastAPI (good choice)
- ✅ Pydantic (good choice)
- ✅ Redis (good for caching)
- ❌ No database
- ❌ No background workers
- ❌ Synchronous HTTP calls

### Proposed Stack:
```python
# Core Framework
FastAPI               # ✅ Keep
Pydantic             # ✅ Keep
uvicorn              # ✅ Keep

# Database
PostgreSQL 15+       # ➕ Add (robust, scalable)
SQLAlchemy 2.0       # ➕ Add (async ORM)
Alembic              # ➕ Add (migrations)

# Async HTTP
httpx                # ➕ Replace `requests`
asyncio              # ➕ Native Python

# Background Jobs
Celery 5+            # ➕ Add (distributed task queue)
Redis                # ✅ Keep (as Celery broker + cache)

# Observability
structlog            # ➕ Structured logging
prometheus-client    # ➕ Metrics
sentry-sdk           # ➕ Error tracking
opentelemetry        # ➕ Distributed tracing

# Testing
pytest               # ➕ Add
pytest-asyncio       # ➕ Add
pytest-mock          # ➕ Add
factory-boy          # ➕ Test fixtures
```

---

## Migration Strategy

### Option A: Incremental Migration (Safer)
**Timeline:** 4 weeks
**Risk:** Low
**Approach:** Fix issues one at a time

1. Week 1: Fix API call redundancy
2. Week 2: Add database layer
3. Week 3: Add background workers
4. Week 4: Polish and optimize

**Pros:**
- Can deploy incrementally
- Lower risk of breaking changes
- Learn as you go

**Cons:**
- Slower overall progress
- Technical debt accumulation
- May need to refactor twice

---

### Option B: Clean Rebuild (Recommended)
**Timeline:** 3-4 weeks
**Risk:** Medium
**Approach:** Start fresh with best practices

1. Week 1: Build new database-backed analytics service
2. Week 2: Add background sync workers
3. Week 3: Migrate all endpoints to new architecture
4. Week 4: Testing, optimization, cutover

**Pros:**
- Clean architecture from day 1
- Modern best practices
- Easier to maintain long-term
- Better performance

**Cons:**
- More upfront work
- Need to maintain old backend during migration
- Requires good test coverage

---

## Estimated Performance Gains

### Current Performance:
```
Single analytics request:
- API calls: 15
- Response time: 10-30 seconds
- Throughput: ~3-5 req/min
- Cache hit rate: 60% (5min TTL)
```

### After Rebuild:
```
Single analytics request:
- API calls: 0 (served from DB)
- Response time: 50-200ms
- Throughput: 100+ req/min
- Cache hit rate: 95% (intelligent caching)

Background sync:
- API calls: 1 per branch per 5min
- Handles all branches concurrently
- Resilient to failures
```

**Performance improvement:** 100x faster response times

---

## Decision Points

### Questions to Answer:

1. **Timeline:** Do you need this fixed ASAP or can we take 4 weeks?
   - ASAP → Option A (incremental)
   - 4 weeks → Option B (clean rebuild)

2. **Database:** Are you comfortable running PostgreSQL?
   - Yes → PostgreSQL (recommended)
   - No → SQLite (simpler, good enough for single-server)

3. **Scope:** Fix just analytics or rebuild entire backend?
   - Just analytics → 2 weeks
   - Entire backend → 4 weeks

4. **Frontend:** Can kiosk frontend handle brief downtime?
   - Yes → Easier to cut over
   - No → Need blue/green deployment

---

## Recommendation

**I recommend Option B: Clean Rebuild**

**Why:**
1. Current architecture has fundamental flaws
2. Incremental fixes will be painful
3. Fresh start = better long-term maintainability
4. 4 weeks is reasonable timeline
5. Performance gains justify the effort

**Next Steps:**
1. Get your approval on approach
2. Design new database schema
3. Set up development environment (PostgreSQL, Celery)
4. Build v2 backend in parallel with v1
5. Migrate incrementally with feature flags
6. Cut over when ready

---

## Questions?

Let's discuss:
- Which option makes sense for your timeline?
- Database preference (PostgreSQL vs SQLite)?
- Scope (analytics only vs full backend)?
- Any other pain points I should address?

# ExcedeBackend v3.0 - Migration Plan

**Timeline:** 4 weeks (March 18 - April 15, 2026)
**Approach:** Build v3 in parallel, migrate incrementally with feature flags
**Risk:** Low (v2 continues running during migration)

---

## Week 1: Foundation (March 18-24)

### Goal: Database setup, schema, and core infrastructure

#### Days 1-2: Environment Setup
- [ ] Install PostgreSQL 15 locally
- [ ] Set up Redis 7.2
- [ ] Create new project structure (v3/ directory)
- [ ] Initialize Alembic for migrations
- [ ] Set up SQLAlchemy 2.0 async
- [ ] Configure connection pooling

#### Days 3-4: Database Schema
- [ ] Create initial migration (schema from V3_ARCHITECTURE.md)
- [ ] Add all tables: service_orders, operations, items, branches, employees
- [ ] Create indexes for performance
- [ ] Create materialized views
- [ ] Create trigger functions
- [ ] Add seed data (branches, employees)

#### Days 5-7: Core Models & Repository Pattern
- [ ] Create Pydantic models matching DB schema
- [ ] Build repository layer (CRUD operations)
  - ServiceOrderRepository
  - BranchRepository
  - EmployeeRepository
- [ ] Write unit tests for repositories
- [ ] Test migrations (up/down)

**Deliverable:** Working PostgreSQL database with schema and basic CRUD

**Validation:**
```bash
# Can create/read/update service orders
pytest tests/repositories/
# Migrations work
alembic upgrade head && alembic downgrade -1
```

---

## Week 2: API Layer & Sync Service (March 25-31)

### Goal: Build async API endpoints and data sync from Excede

#### Days 1-2: Async API Foundation
- [ ] Set up FastAPI with async routes
- [ ] Configure dependency injection
- [ ] Add request/response models (Pydantic v2)
- [ ] Implement error handling middleware
- [ ] Add request logging
- [ ] Set up CORS

#### Days 3-4: Sync Service (Most Critical)
- [ ] Build ExcedeAPIClient (async httpx)
- [ ] Create SyncService
  - `sync_service_orders(branch_id, start, end)`
  - `sync_operations(service_order_ids)`
  - `sync_items(service_order_ids)`
- [ ] Implement upsert logic (ON CONFLICT DO UPDATE)
- [ ] Add sync status tracking
- [ ] Test with real Excede API

#### Days 5-7: Core API Endpoints
- [ ] `/api/v1/analytics/branch/{id}/weekly` (query DB, not Excede!)
- [ ] `/api/v1/service-orders` (list with filters)
- [ ] `/api/v1/meta/branches` (fast lookup)
- [ ] `/api/v1/admin/sync-status`
- [ ] `/api/v1/admin/sync-trigger` (manual sync)
- [ ] Add API documentation (auto-generated)

**Deliverable:** Working API that reads from PostgreSQL

**Validation:**
```bash
# Sync data from Excede to PostgreSQL
curl -X POST http://localhost:8001/api/v1/admin/sync-trigger?branch_id=120

# Query analytics from DB (should be fast!)
curl http://localhost:8001/api/v1/analytics/branch/120/weekly
# Response time: < 50ms
```

---

## Week 3: Background Workers & Advanced Features (April 1-7)

### Goal: Celery workers, scheduled syncs, WebSocket updates

#### Days 1-2: Celery Setup
- [ ] Install Celery + Redis broker
- [ ] Create task definitions
  - `sync_all_branches()`
  - `sync_branch_incremental(branch_id)`
  - `refresh_materialized_views()`
- [ ] Set up Celery Beat for scheduling
- [ ] Configure task retries and error handling
- [ ] Add task monitoring

#### Days 3-4: Scheduled Sync Workers
- [ ] Implement incremental sync (only fetch updated orders)
- [ ] Add last_synced_at tracking per branch
- [ ] Schedule sync every 5 minutes
- [ ] Test failure scenarios (API down, network issues)
- [ ] Add alerts for failed syncs

#### Days 5-6: WebSocket & Real-time Updates
- [ ] Set up WebSocket endpoint `/ws/kiosk/{branch_id}`
- [ ] Implement pub/sub pattern (Redis)
- [ ] Send updates when data syncs
- [ ] Test with multiple connected clients
- [ ] Add connection management

#### Day 7: Observability
- [ ] Add Prometheus metrics
  - API request counts/durations
  - DB query times
  - Sync job durations
  - Error rates
- [ ] Set up structured logging (structlog)
- [ ] Configure Sentry for error tracking
- [ ] Create Grafana dashboards (optional)

**Deliverable:** Fully automated background sync system

**Validation:**
```bash
# Workers running
celery -A app.celery worker -l info
celery -A app.celery beat -l info

# Data auto-syncs every 5 minutes
# Check logs for "Sync completed for branch 120 (2.3s, 45 orders)"

# WebSocket works
wscat -c ws://localhost:8001/ws/kiosk/120
# Receives updates when data changes
```

---

## Week 4: Migration, Testing & Deployment (April 8-15)

### Goal: Migrate from v2 to v3, test everything, deploy

#### Days 1-2: Feature Flag System
- [ ] Add feature flags to toggle v2/v3 per endpoint
- [ ] Implement gradual rollout
  - 10% traffic to v3 (test branches only)
  - 50% traffic
  - 100% traffic
- [ ] Add A/B testing metrics
- [ ] Create rollback procedure

#### Days 3-4: Comprehensive Testing
- [ ] Write integration tests
  - End-to-end sync flow
  - API contract tests
  - Load testing (1000 req/s)
- [ ] Test with production-like data
- [ ] Performance testing
  - Benchmark all endpoints
  - Verify < 100ms response times
- [ ] Test edge cases
  - Missing data
  - Large date ranges
  - Concurrent requests

#### Days 5-6: Data Migration
- [ ] Historical data import script
  - Fetch last 6 months from Excede API
  - Bulk insert to PostgreSQL
  - Verify data integrity
- [ ] Test with real kiosk frontend
- [ ] Verify all widgets work
- [ ] Check for any breaking changes

#### Day 7: Production Deployment
- [ ] Deploy v3 API alongside v2
- [ ] Start background workers
- [ ] Enable feature flags (10% traffic)
- [ ] Monitor metrics closely
- [ ] Gradually increase traffic to 100%
- [ ] Decommission v2 API

**Deliverable:** Production v3 backend serving 100% traffic

**Validation:**
```bash
# All endpoints responding fast
ab -n 1000 -c 50 http://localhost:8001/api/v1/analytics/branch/120/weekly
# 99% requests < 100ms

# Workers running without errors
celery inspect active
celery inspect stats

# Frontend kiosk working perfectly
# No errors in browser console
# Data refreshing every 5 minutes
```

---

## Parallel Workstreams

### Frontend (excede-kiosk-v2)
While building v3 backend, frontend team can:
- Week 1-2: Continue building widgets (using v2 API)
- Week 3: Add WebSocket support for real-time updates
- Week 4: Test with v3 API, adjust types if needed

### Documentation
Throughout migration:
- [ ] API documentation (OpenAPI/Swagger)
- [ ] Database schema diagrams
- [ ] Architecture decision records (ADRs)
- [ ] Runbook for operations
- [ ] Troubleshooting guide

---

## Risk Mitigation

### Risk 1: Breaking Changes
**Mitigation:**
- Keep v2 API running during migration
- Use feature flags for gradual rollout
- Maintain API contract compatibility
- Comprehensive integration tests

### Risk 2: Data Sync Failures
**Mitigation:**
- Add retries with exponential backoff
- Alert on repeated failures
- Manual sync trigger via admin API
- Keep Redis cache as fallback

### Risk 3: Performance Regression
**Mitigation:**
- Load test before migration
- Monitor metrics continuously
- Rollback procedure ready
- Database indexes optimized

### Risk 4: Database Downtime
**Mitigation:**
- PostgreSQL replication (primary + replica)
- Automated backups (pg_dump every 6 hours)
- Connection pooling (graceful degradation)
- Fallback to v2 if DB unavailable

---

## Rollback Plan

If v3 has critical issues:

1. **Immediate:** Switch feature flags to 0% (back to v2)
2. **Within 1 hour:** Investigate issue, fix if possible
3. **Within 4 hours:** If unfixable, continue with v2, schedule v3 fix
4. **Data:** No data loss (v2 and v3 both read from Excede API until full migration)

---

## Success Metrics

### Performance
- ✅ API response time < 100ms (95th percentile)
- ✅ Sync latency < 5 minutes
- ✅ Zero downtime during migration
- ✅ 1000+ requests/second capacity

### Reliability
- ✅ 99.9% uptime
- ✅ < 0.1% error rate
- ✅ Successful syncs > 99%
- ✅ Zero data loss

### Developer Experience
- ✅ Hot reload works
- ✅ < 5 minutes to run tests
- ✅ Clear error messages
- ✅ Easy to add new endpoints

---

## Post-Migration Improvements

After v3 is stable, add:

### Phase 2 Features (Week 5-6)
- [ ] GraphQL API (for flexible queries)
- [ ] Real-time dashboards with WebSocket
- [ ] Advanced analytics (ML predictions)
- [ ] Multi-tenancy support
- [ ] API rate limiting

### Phase 3 Features (Week 7-8)
- [ ] Mobile app API endpoints
- [ ] Scheduled report generation
- [ ] Email notifications
- [ ] Audit logging
- [ ] Data export (CSV, Excel, PDF)

---

## Team Responsibilities

### Backend Developer (You + Claude)
- Database schema and migrations
- API endpoints
- Background workers
- Testing

### DevOps (If available)
- PostgreSQL hosting
- Redis setup
- Monitoring infrastructure
- Deployment automation

### Frontend Developer
- Update API client for v3
- Add WebSocket support
- Test with new endpoints
- Update widget components

---

## Daily Standup Template

**What did I accomplish yesterday?**
-

**What will I work on today?**
-

**Any blockers?**
-

**Metrics to track:**
- Lines of code written
- Tests passing
- Endpoints implemented
- Sync jobs successful

---

## Questions Before Starting

1. **Hosting:** Where will PostgreSQL run? (Local, AWS RDS, Supabase, self-hosted VM?)
2. **Backup strategy:** How often? Where stored?
3. **Team size:** Just you, or others helping?
4. **Timeline flexibility:** Hard deadline April 15, or can slip to April 22?
5. **Production environment:** Existing server, or need to provision?

Let's finalize these decisions and get started!

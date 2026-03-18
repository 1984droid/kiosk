# Excede Backend API v3.0

**Production-grade REST API for Excede business management system integration**

Built with Django 6.0 + Django REST Framework, featuring enterprise-level authentication, caching, monitoring, and comprehensive API documentation.

---

## 📋 Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [API Documentation](#api-documentation)
- [Authentication](#authentication)
- [API Versioning](#api-versioning)
- [Caching Strategy](#caching-strategy)
- [Monitoring & Health](#monitoring--health)
- [Data Models](#data-models)
- [Development](#development)
- [Deployment](#deployment)
- [API Reference](#api-reference)

---

## ✨ Features

### Core API
- ✅ **7 Resource Endpoints** - Branches, Employees, Punches, Customers, Service Orders, Parts Orders, Parts Transfers
- ✅ **Comprehensive Filtering** - Advanced query filters, search, and ordering
- ✅ **Pagination** - 100 items per page with customizable limits
- ✅ **OpenAPI/Swagger** - Auto-generated interactive documentation
- ✅ **CORS Support** - Configured for frontend integration

### Security & Authentication
- ✅ **API Key Authentication** - Secure token-based access
- ✅ **Rate Limiting** - 10,000 requests/hour per authenticated key
- ✅ **Usage Logging** - Complete audit trail of all API requests
- ✅ **Endpoint Permissions** - Granular access control per API key

### Performance
- ✅ **Multi-Layer Caching** - Redis-backed with automatic invalidation
- ✅ **Query Optimization** - select_related() and prefetch_related()
- ✅ **Cache Warming** - Pre-populate frequently accessed data
- ✅ **Response Headers** - X-Cache: HIT/MISS for debugging

### Monitoring & Observability
- ✅ **Health Checks** - `/health/` and `/health/detailed/` endpoints
- ✅ **Metrics Dashboard** - Real-time system, database, cache, and API metrics
- ✅ **Structured Logging** - JSON logs with correlation IDs
- ✅ **Performance Tracking** - Automatic slow query detection

### API Versioning
- ✅ **URL Versioning** - `/api/v1/`, `/api/v2/` (planned)
- ✅ **Header Versioning** - `Accept: application/json; version=1.0`
- ✅ **Deprecation Warnings** - Automatic sunset notifications
- ✅ **Changelog** - Complete version history

---

## 🚀 Quick Start

### Prerequisites
- Python 3.14+
- Redis (for caching)
- SQLite (development) or PostgreSQL (production)

### Installation

```bash
# 1. Clone the repository
cd django-v3

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations
python manage.py migrate

# 4. Create an API key
python manage.py shell
>>> from core.models import APIKey
>>> key = APIKey.objects.create(name="Development Key", created_by="Admin", is_active=True)
>>> print(f"API Key: {key.key}")
>>> exit()

# 5. Warm the cache (optional but recommended)
python manage.py manage_cache warm

# 6. Start the server
python manage.py runserver 8000
```

### First API Request

```bash
# Test health check (no auth required)
curl http://localhost:8000/health/

# Test authenticated endpoint
curl -H "Authorization: ApiKey YOUR_API_KEY" \
     http://localhost:8000/api/v1/branches/
```

---

## 📚 API Documentation

### Interactive Documentation
- **Swagger UI**: http://localhost:8000/api/docs/
- **OpenAPI Schema**: http://localhost:8000/api/schema/

### Endpoint Overview

| Endpoint | Description | Methods |
|----------|-------------|---------|
| `/api/v1/branches/` | Branch/location management | GET |
| `/api/v1/employees/` | Employee directory | GET |
| `/api/v1/employee-punches/` | Time tracking/punches | GET |
| `/api/v1/customers/` | Customer database | GET |
| `/api/v1/service-orders/` | Repair orders (ROs) | GET |
| `/api/v1/parts-orders/` | Parts sales | GET |
| `/api/v1/parts-transfers/` | Inventory transfers | GET |

### Custom Actions

```bash
# Branch statistics
GET /api/v1/branches/{brn_id}/stats/?days=30

# Employee punches
GET /api/v1/employees/{emp_id}/punches/?days=7

# Currently clocked-in employees
GET /api/v1/employee-punches/clocked_in/

# Service order operations
GET /api/v1/service-orders/{id}/operations/

# Service order items
GET /api/v1/service-orders/{id}/items/
```

---

## 🔐 Authentication

### API Key Setup

1. **Create API Key** (Django Admin or shell):
```python
from core.models import APIKey
key = APIKey.objects.create(
    name="Production App",
    created_by="DevOps",
    is_active=True,
    is_read_only=True,
    rate_limit_per_hour=10000
)
print(key.key)  # excede_xxxxxxxxxxxxx
```

2. **Use in requests**:
```bash
# Header (recommended)
curl -H "Authorization: ApiKey excede_xxxxx" \
     http://localhost:8000/api/v1/branches/

# Query parameter (for testing only)
curl "http://localhost:8000/api/v1/branches/?api_key=excede_xxxxx"
```

### API Key Management

```python
# Restrict to specific endpoints
key.allowed_endpoints = ['/api/v1/branches/', '/api/v1/employees/']
key.save()

# Set expiration
from datetime import timedelta
from django.utils import timezone
key.expires_at = timezone.now() + timedelta(days=90)
key.save()

# View usage stats
key.total_requests  # Total request count
key.last_used_at    # Last access timestamp
```

---

## 🔄 API Versioning

### Version Information
```bash
# List all versions
GET /api/versions/

# Get specific version details
GET /api/versions/1.0/

# View changelog
GET /api/changelog/
```

### Using Versions

```bash
# URL path (recommended)
GET /api/v1/branches/

# Accept header
GET /api/v1/branches/
Accept: application/json; version=1.0

# Query parameter
GET /api/v1/branches/?version=1.0
```

### Current Versions
- **v1.0** (Current) - Full feature set, stable
- **v2.0** (Planned) - GraphQL, WebSockets, batch operations

---

## ⚡ Caching Strategy

### Cache Timeouts
- **Branches**: 1 hour (master data)
- **Employees**: 30 minutes (master data)
- **Customers**: 30 minutes (master data)
- **Service Orders**: 5 minutes (transactional)
- **Parts Orders**: 5 minutes (transactional)
- **Employee Punches**: 2 minutes (real-time)
- **Stats/Aggregations**: 10 minutes

### Cache Management

```bash
# Warm cache (pre-populate)
python manage.py manage_cache warm

# Clear all cache
python manage.py manage_cache clear

# View cache statistics
python manage.py manage_cache stats
```

### Cache Headers
```bash
curl -I http://localhost:8000/api/v1/branches/
X-Cache: MISS  # First request
X-Cache: HIT   # Subsequent requests (cached)
```

---

## 📊 Monitoring & Health

### Health Checks

```bash
# Basic health check
GET /health/
Response: {"status": "healthy", "timestamp": "..."}

# Detailed health check
GET /health/detailed/
Response: {
  "status": "healthy",
  "checks": {
    "database": {"status": "healthy", "latency_ms": 5},
    "cache": {"status": "healthy"},
    "system": {"status": "healthy", "cpu_percent": 15.2}
  }
}
```

### Metrics Dashboard

```bash
GET /api/v1/metrics/  # Requires authentication

Response: {
  "system": {
    "cpu": {"percent": 12.5, "count": 8},
    "memory": {"total_mb": 16384, "available_mb": 8192}
  },
  "database": {"queries_count": 42, "latency_ms": 3},
  "cache": {"hits": 1523, "misses": 87, "hit_rate": "94.59%"},
  "api": {
    "total_requests": 5234,
    "avg_duration_ms": 45,
    "slow_requests": 3
  }
}
```

### Request Correlation

Every request gets a unique ID for tracing:
```bash
curl -I http://localhost:8000/api/v1/branches/
X-Request-ID: 5ba387af-d55a-479a-af74-37253e5bf0a2
X-Response-Time: 24ms
```

---

## 📦 Data Models

### Branch
- **Primary Key**: `brn_id` (VARCHAR)
- **Fields**: brn_name, brn_desc, active, weekly goals
- **Relationships**: employees, service_orders, parts_orders

### Employee
- **Primary Key**: `emp_id` (VARCHAR)
- **Fields**: emp_fname, emp_lname, emp_title, brn_id, active
- **Computed**: full_name

### EmployeePunch
- **Primary Key**: `id` (INTEGER)
- **Fields**: emp_id, date_start, date_end, punch_type, mins_elapsed
- **Computed**: duration_hours, is_clocked_in

### Customer
- **Primary Key**: `cus_id` (VARCHAR)
- **Fields**: cus_name, cus_type, cus_phone, cus_email, active

### ServiceOrder
- **Primary Key**: `id` (VARCHAR)
- **Fields**: brn_id, cus_id, date_invoice, amt_labor, amt_parts, amt_total
- **Computed**: labor_profit, parts_profit, total_profit
- **Relationships**: operations, items

### PartsOrder
- **Primary Key**: `id` (VARCHAR)
- **Fields**: brn_id, cus_id, date_invoice, amt_parts, amt_total
- **Relationships**: items

### PartsTransfer
- **Primary Key**: `id` (VARCHAR)
- **Fields**: from_brn_id, to_brn_id, date_created, status
- **Relationships**: items

---

## 🛠️ Development

### Project Structure
```
django-v3/
├── core/
│   ├── models.py              # Data models
│   ├── serializers.py         # DRF serializers
│   ├── views.py               # API endpoints
│   ├── authentication.py      # API key auth
│   ├── cache.py               # Caching layer
│   ├── monitoring.py          # Health & metrics
│   ├── versioning.py          # API versioning
│   ├── logging_config.py      # Structured logging
│   ├── management/commands/   # CLI commands
│   └── tests/                 # Test suite
├── config/
│   ├── settings.py            # Django settings
│   └── urls.py                # URL routing
├── logs/                      # Log files
└── requirements.txt           # Dependencies
```

### Running Tests

```bash
# Run all tests
python manage.py test

# Run specific test suite
python manage.py test core.tests.test_api_authentication

# Run with coverage
coverage run --source='.' manage.py test
coverage report
```

### Code Quality

```bash
# Format code
black core/

# Lint
flake8 core/

# Type checking
mypy core/
```

---

## 🚢 Deployment

### Environment Variables

```bash
# Required
export DJANGO_SECRET_KEY="your-secret-key"
export DJANGO_DEBUG=False
export DJANGO_ALLOWED_HOSTS="api.example.com,localhost"

# Database
export DATABASE_URL="postgresql://user:pass@localhost:5432/excede"

# Redis
export REDIS_URL="redis://localhost:6379/0"

# Excede API
export EXCEDE_API_KEY="your-excede-api-key"
export EXCEDE_API_URL="https://api.excede.com"
```

### Production Checklist

- [ ] Set `DEBUG = False` in settings
- [ ] Use PostgreSQL database
- [ ] Configure Redis for caching
- [ ] Set up proper SECRET_KEY
- [ ] Configure ALLOWED_HOSTS
- [ ] Set up SSL/TLS certificates
- [ ] Configure log aggregation (ELK, Splunk)
- [ ] Set up monitoring alerts
- [ ] Create API keys for applications
- [ ] Configure rate limits appropriately
- [ ] Set up automated backups
- [ ] Configure CORS for production domains

### Docker Deployment

```dockerfile
FROM python:3.14-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
RUN python manage.py collectstatic --noinput

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

---

## 📖 API Reference

See [API_REFERENCE.md](docs/API_REFERENCE.md) for detailed endpoint documentation.

See [DATA_CONTRACT.md](docs/DATA_CONTRACT.md) for complete schema definitions.

---

## 🔧 Troubleshooting

### Common Issues

**API returns 401 Unauthorized**
- Check API key is valid: `APIKey.objects.get(key='your-key').is_valid()`
- Verify header format: `Authorization: ApiKey excede_xxxxx`

**Slow responses**
- Check cache hit rate: `python manage.py manage_cache stats`
- Warm the cache: `python manage.py manage_cache warm`
- Check slow query log: `tail -f logs/performance.log`

**Rate limit exceeded**
- Check key limit: `APIKey.objects.get(key='your-key').rate_limit_per_hour`
- Increase limit or implement request batching

---

## 📄 License

Proprietary - All rights reserved

---

## 👥 Support

For support, contact: [your-support-email]

**API Version**: 3.0.0
**Last Updated**: 2026-03-18
**Status**: Production Ready ✅

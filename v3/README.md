# ExcedeBackend v3.0

Modern, production-ready backend with PostgreSQL, async FastAPI, and Celery workers.

## Tech Stack

- **Python:** 3.12
- **Framework:** FastAPI 0.132+
- **Database:** PostgreSQL 15+ with SQLAlchemy 2.0 (async)
- **Cache/Queue:** Redis 7.4+
- **Workers:** Celery 5.6+
- **Validation:** Pydantic 2.12+

## Quick Start

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows)
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -e ".[dev]"
```

### 2. Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env with your database credentials
```

### 3. Set Up Database

```bash
# Create database
psql -U postgres -c "CREATE DATABASE excede_v3_db;"
psql -U postgres -c "CREATE USER excede_v3 WITH PASSWORD 'dev_password_123';"
psql -U postgres -c "GRANT ALL PRIVILEGES ON DATABASE excede_v3_db TO excede_v3;"

# Run migrations
alembic upgrade head
```

### 4. Start Services

```bash
# Terminal 1: Start API server
uvicorn app.main:app --reload --port 8002

# Terminal 2: Start Celery worker
celery -A app.celery_app worker --loglevel=info

# Terminal 3: Start Celery beat (scheduler)
celery -A app.celery_app beat --loglevel=info
```

### 5. Verify

- API Docs: http://localhost:8002/docs
- Health Check: http://localhost:8002/health

## Development

### Run Tests

```bash
pytest
pytest -v  # Verbose
pytest --cov  # With coverage
```

### Code Quality

```bash
# Format code
ruff format .

# Lint code
ruff check .

# Type check
mypy app/
```

### Database Migrations

```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

## Project Structure

```
v3/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── config.py            # Settings
│   ├── database.py          # DB connection
│   ├── celery_app.py        # Celery setup
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas
│   ├── repositories/        # Database access
│   ├── services/            # Business logic
│   └── api/
│       └── v1/              # API routes
├── alembic/                 # Migrations
├── tests/                   # Tests
├── pyproject.toml          # Project config
└── .env                    # Environment vars
```

## Architecture

- **API Layer:** FastAPI with async endpoints
- **Repository Pattern:** Abstracted database access
- **Service Layer:** Business logic
- **Background Workers:** Celery for scheduled tasks
- **Database:** PostgreSQL with materialized views

## Performance

- API response time: < 100ms (95th percentile)
- Concurrent requests: 500+
- Auto-sync: Every 5 minutes

## Documentation

- [Architecture](../docs/V3_ARCHITECTURE.md)
- [Migration Plan](../docs/V3_MIGRATION_PLAN.md)
- [Week 1 Checklist](../docs/WEEK1_CHECKLIST.md)

## License

MIT

# Windows Development Setup

**Goal:** Run v3 backend locally on Windows for development
**Benefits:** Develop and test before deploying to Linux server

---

## Step 1: Install PostgreSQL on Windows

### Option A: PostgreSQL Official Installer (Recommended)
1. Download: https://www.enterprisedb.com/downloads/postgres-postgresql-downloads
   - Version: PostgreSQL 15 or 16 (stable)
   - Platform: Windows x86-64

2. Run installer:
   - Installation Directory: `C:\Program Files\PostgreSQL\15`
   - Data Directory: `C:\Program Files\PostgreSQL\15\data`
   - Port: `5432` (default)
   - **Set superuser password:** (remember this!)
   - Locale: Default

3. Add to PATH:
   - `C:\Program Files\PostgreSQL\15\bin`

4. Verify installation:
```powershell
psql --version
# Should show: psql (PostgreSQL) 15.x
```

### Option B: Use Existing PostgreSQL (If you have it)
```powershell
# Check if already installed
psql --version

# If yes, just create new database (see Step 2)
```

---

## Step 2: Create Database for v3

```powershell
# Open PowerShell as Administrator

# Connect to PostgreSQL
psql -U postgres

# In psql prompt:
CREATE DATABASE excede_v3_db;
CREATE USER excede_v3 WITH PASSWORD 'dev_password_123';
GRANT ALL PRIVILEGES ON DATABASE excede_v3_db TO excede_v3;
\q
```

Test connection:
```powershell
psql -U excede_v3 -d excede_v3_db -c "SELECT version();"
```

---

## Step 3: Install Redis on Windows

### Option A: WSL2 + Redis (Recommended)
```powershell
# Install WSL2 (if not already)
wsl --install

# Inside WSL2:
sudo apt update
sudo apt install redis-server
sudo service redis-server start

# Test
redis-cli ping
# Should return: PONG
```

### Option B: Windows Redis Port (Easier but unofficial)
1. Download: https://github.com/tporadowski/redis/releases
   - Get `Redis-x64-5.0.14.1.zip`

2. Extract to `C:\Redis`

3. Run Redis:
```powershell
cd C:\Redis
.\redis-server.exe
```

4. Test (in new terminal):
```powershell
cd C:\Redis
.\redis-cli.exe ping
# Should return: PONG
```

**Tip:** Add Redis as Windows Service (optional):
```powershell
cd C:\Redis
.\redis-server.exe --service-install redis.windows.conf
.\redis-server.exe --service-start
```

---

## Step 4: Set Up v3 Project

```powershell
cd C:\NextGenProjects\ExcedeBackend

# Create v3 directory
mkdir v3
cd v3

# Create Python virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install core dependencies
pip install --upgrade pip
pip install fastapi[all] sqlalchemy[asyncio] alembic asyncpg psycopg2-binary redis celery httpx pydantic-settings
```

### Create requirements.txt
```powershell
# Inside v3/ directory
pip freeze > requirements.txt
```

---

## Step 5: Create Environment File

Create `v3/.env`:
```env
# Database
DATABASE_URL=postgresql+asyncpg://excede_v3:dev_password_123@localhost:5432/excede_v3_db

# Redis
REDIS_URL=redis://localhost:6379/0

# Excede API (copy from current .env)
EXCEDE_API_URL=https://your-excede-url
EXCEDE_API_KEY=your-api-key

# Development
DEBUG=True
LOG_LEVEL=DEBUG
```

---

## Step 6: Project Structure

```
v3/
├── .venv/                    # Virtual environment
├── .env                      # Environment variables
├── alembic/                  # Database migrations
│   ├── versions/            # Migration scripts
│   └── env.py
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Settings (loads .env)
│   ├── database.py          # Database connection
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── service_order.py
│   │   ├── branch.py
│   │   └── employee.py
│   ├── schemas/             # Pydantic schemas
│   │   ├── __init__.py
│   │   └── service_order.py
│   ├── repositories/        # Database access layer
│   │   ├── __init__.py
│   │   └── service_order.py
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   └── analytics.py
│   └── api/                 # API routes
│       ├── __init__.py
│       ├── v1/
│       │   ├── __init__.py
│       │   └── analytics.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_repositories.py
├── alembic.ini              # Alembic config
└── requirements.txt
```

---

## Step 7: Verify Everything Works

```powershell
# Check PostgreSQL
psql -U excede_v3 -d excede_v3_db -c "SELECT version();"

# Check Redis (if using WSL)
wsl redis-cli ping

# Check Redis (if using Windows port)
cd C:\Redis
.\redis-cli.exe ping

# Check Python environment
cd C:\NextGenProjects\ExcedeBackend\v3
.\.venv\Scripts\Activate.ps1
python --version  # Should be 3.11+
pip list  # Should show all packages
```

---

## Running v3 Backend Locally

```powershell
cd C:\NextGenProjects\ExcedeBackend\v3
.\.venv\Scripts\Activate.ps1

# Run database migrations
alembic upgrade head

# Start FastAPI server
uvicorn app.main:app --reload --port 8002
# v3 on port 8002, v2 stays on 8001

# In separate terminal: Start Celery worker
celery -A app.celery worker --loglevel=info

# In separate terminal: Start Celery beat (scheduler)
celery -A app.celery beat --loglevel=info
```

---

## Development Workflow

1. **Edit code** in v3/ directory
2. **Create migration** when changing models:
   ```powershell
   alembic revision --autogenerate -m "add new column"
   alembic upgrade head
   ```
3. **Run tests**:
   ```powershell
   pytest
   ```
4. **Check API docs** at: http://localhost:8002/docs

---

## Deploy to Linux Later

When ready to deploy:
1. Export database schema: `pg_dump excede_v3_db > schema.sql`
2. Copy v3/ directory to Linux server
3. Run `setup_server.sh` (the script we created)
4. Import schema: `psql -U excede_v3 -d excede_v3_db < schema.sql`
5. Configure nginx
6. Start services

---

## Advantages of This Approach

✅ **Develop locally** - Fast iteration, no network latency
✅ **Test thoroughly** - All components on your machine
✅ **Debug easily** - Direct access to logs and DB
✅ **Deploy when ready** - Move to production when stable
✅ **Keep v2 running** - No disruption to current system

---

## Next Steps

1. Install PostgreSQL on Windows
2. Install Redis (WSL2 or Windows port)
3. Create v3 project structure
4. Initialize database and migrations
5. Start building!

Ready to start? Let me know when PostgreSQL and Redis are installed!

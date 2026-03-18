# Week 1: Foundation Setup - Checklist

**Goal:** Database setup, schema, and core infrastructure
**Dates:** March 18-24, 2026

---

## Server Setup (On Linux Box)

### Step 1: Run Setup Script
```bash
# Copy setup script to your Linux server
scp scripts/setup_server.sh user@your-server:/tmp/

# SSH into server
ssh user@your-server

# Run setup script with sudo
cd /tmp
sudo bash setup_server.sh
```

### Step 2: Secure the Database
```bash
# Change default password
sudo -u postgres psql
ALTER USER excede_v3 WITH PASSWORD 'your_secure_password_here';
\q
```

### Step 3: Test Connections
```bash
# Test PostgreSQL
psql -h localhost -U excede_v3 -d excede_v3_db -c "SELECT version();"

# Test Redis
redis-cli ping
# Should return: PONG
```

### Step 4: Get Connection Details
```bash
# Your server IP
ip addr show

# Note your connection string:
# postgresql+asyncpg://excede_v3:YOUR_PASSWORD@YOUR_SERVER_IP:5432/excede_v3_db
```

---

## Local Development Setup (On Windows)

### Step 1: Create v3 Project Structure
- [ ] Created `v3/` directory in ExcedeBackend
- [ ] Created initial project structure
- [ ] Set up Python virtual environment
- [ ] Installed dependencies

### Step 2: Configure Environment
- [ ] Created `.env` file with database connection
- [ ] Added Redis connection string
- [ ] Configured Excede API credentials

### Step 3: Set Up Alembic
- [ ] Initialized Alembic for migrations
- [ ] Created initial migration script
- [ ] Configured async SQLAlchemy

### Step 4: Create Database Schema
- [ ] Branches table
- [ ] Employees table
- [ ] Service Orders table
- [ ] Service Order Operations table
- [ ] Service Order Items table
- [ ] Materialized views
- [ ] Indexes

### Step 5: Test Database Connection
- [ ] Can connect from Windows to Linux PostgreSQL
- [ ] Can run migrations
- [ ] Can insert/query test data

---

## Deliverables

- [x] Server setup script (`scripts/setup_server.sh`)
- [ ] V3 project structure (`v3/` directory)
- [ ] Database schema migration (`v3/alembic/versions/001_initial_schema.py`)
- [ ] SQLAlchemy models (`v3/app/models/`)
- [ ] Repository pattern (`v3/app/repositories/`)
- [ ] Unit tests (`v3/tests/`)

---

## Commands Reference

### Run Migrations
```bash
cd v3
alembic upgrade head      # Apply all migrations
alembic downgrade -1      # Rollback one migration
alembic revision --autogenerate -m "description"  # Create new migration
```

### Start Development Server
```bash
cd v3
uvicorn app.main:app --reload --port 8002  # v3 on different port
```

### Run Tests
```bash
cd v3
pytest
pytest tests/repositories/  # Just repository tests
pytest -v  # Verbose output
```

---

## Troubleshooting

### Cannot connect to PostgreSQL from Windows
```bash
# On Linux server, check firewall
sudo ufw status
sudo ufw allow 5432/tcp

# Check PostgreSQL is listening
sudo netstat -plnt | grep 5432

# Check pg_hba.conf has your Windows machine IP
sudo nano /etc/postgresql/18/main/pg_hba.conf
# Add: host    excede_v3_db    excede_v3    YOUR_WINDOWS_IP/32    scram-sha-256

# Restart PostgreSQL
sudo systemctl restart postgresql
```

### Redis not working
```bash
# Check Redis is running
sudo systemctl status redis-server

# Test connection
redis-cli ping

# Check logs
sudo journalctl -u redis-server -n 50
```

### Alembic migration fails
```bash
# Check database connection
psql -h YOUR_SERVER_IP -U excede_v3 -d excede_v3_db

# Reset migrations (if needed)
alembic downgrade base
alembic upgrade head

# Check Alembic logs
cat alembic.log
```

---

## Progress Tracker

**Day 1-2:** Environment Setup
- [x] Server setup script created
- [ ] Ran setup script on Linux box
- [ ] Database and Redis installed
- [ ] Connection tested from Windows

**Day 3-4:** Database Schema
- [ ] Alembic initialized
- [ ] Initial migration created
- [ ] All tables created
- [ ] Indexes and views added

**Day 5-7:** Core Models & Repositories
- [ ] SQLAlchemy models defined
- [ ] Repository classes implemented
- [ ] Unit tests written
- [ ] CRUD operations tested

---

## Next Week Preview

Week 2 will focus on:
- Async API endpoints
- Sync service (fetch from Excede API → PostgreSQL)
- Testing with real data
- Basic admin endpoints

---

## Questions/Blockers

*Document any issues here:*

1. Server IP address: `_______________`
2. Database password set: `Yes / No`
3. Can connect from Windows: `Yes / No`
4. Any firewall issues: `_______________`

---

Ready to start? Let's do Day 1-2 setup first!

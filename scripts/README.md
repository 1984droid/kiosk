# ExcedeBackend Scripts

Utility scripts for ExcedeBackend operations.

---

## 🔄 Cache Management

### refresh_cache.py / refresh_cache.ps1 / refresh_cache.bat

Manually refresh all Redis cache entries for shop floor and billed analytics dashboards.

**Quick Start:**
```powershell
# Refresh all branches (PowerShell)
.\scripts\refresh_cache.ps1

# Refresh all branches (Batch)
.\scripts\refresh_cache.bat

# Refresh specific branches only (PowerShell)
.\scripts\refresh_cache.ps1 -Branches 190,199

# Refresh specific branches (Python)
python scripts/refresh_cache.py --branches 190 199
```

**What it refreshes:**
- Shop Floor Dashboard (tech cards, efficiency metrics)
- Billed Analytics Dashboard (profit breakdown, weekly trends)

**When to use:**
- After making changes to backend logic
- To force immediate cache update
- Testing new data without waiting for auto-refresh
- After Redis restart

**Note:** The `data_refresher_service.py` runs automatically every 5 minutes to keep cache warm. Use this script only when you need immediate refresh.

---

## 📊 Sales Reports

### scheduled_sales_report.ps1

Generate sales reports via ExcedeBackend API (replaces old Excede_Client export scripts).

**Quick Start:**
```powershell
# Generate last month's salesman report
.\scripts\scheduled_sales_report.ps1 -ReportType salesman

# Generate customer report
.\scripts\scheduled_sales_report.ps1 -ReportType customer

# Custom date range
.\scripts\scheduled_sales_report.ps1 -StartDate "2024-01-01" -EndDate "2024-12-31"
```

**Options:**
- `-ReportType` - "salesman" or "customer" (default: salesman)
- `-StartDate` - Report start date (default: first day of last month)
- `-EndDate` - Report end date (default: last day of last month)
- `-MonthsBack` - Number of months to include (default: 1)
- `-AutoPromote` - Auto-promote .pending files (default: true)
- `-ApiBaseUrl` - Backend API URL (default: http://localhost:8000)

### setup_scheduled_tasks.ps1

Setup Windows scheduled tasks for automated sales reports.

**Usage:**
```powershell
# Run as Administrator
.\scripts\setup_scheduled_tasks.ps1

# Custom configuration
.\scripts\setup_scheduled_tasks.ps1 -ScheduleTime "07:00AM" -ApiBaseUrl "http://server:8000"
```

**Creates:**
- Daily Salesman Report (6:00 AM)
- Daily Customer Report (6:30 AM)
- Weekly Summary (Monday 7:00 AM)

### promote_all_pending.ps1

Promote .pending files to final (replaces old promote_pending.ps1).

**Usage:**
```powershell
.\scripts\promote_all_pending.ps1 -Folder reports
```

### test_api.ps1

Test ExcedeBackend API endpoints.

**Usage:**
```powershell
.\scripts\test_api.ps1
```

**Tests:**
- Health check
- API documentation
- Pending files listing
- Report generation (small test)

**📖 See [Migration Guide](../docs/MIGRATION_GUIDE.md) for migrating from Excede_Client**

---

## WIP Reports

### send_wip_emails.py

Generate and email WIP (Work In Progress) reports.

**Quick Usage:**
```bash
# Send to all branches
python scripts/send_wip_emails.py --all

# Send to specific branches
python scripts/send_wip_emails.py --branches 140,170,190

# Test without sending
python scripts/send_wip_emails.py --all --dry-run
```

**Options:**
- `--all` - Process all branches with open orders
- `--branches BRANCHES` - Comma-separated branch IDs
- `--mapping FILE` - Path to email mapping (default: branch_emails.json)
- `--to EMAILS` - Override recipients
- `--cc EMAILS` - CC recipients
- `--bcc EMAILS` - BCC recipients
- `--output-dir DIR` - Output directory (default: wip_output)
- `--dry-run` - Don't send emails
- `--no-consolidate` - Send separate email per branch
- `--no-stats` - Don't include statistics
- `--no-exclude-dated` - Include invoiced orders
- `--accurate-techs` - Fetch items for accurate tech counts (slower)

### setup_scheduled_task.ps1

Setup Windows Task Scheduler for automated daily WIP emails.

**Usage:**
```powershell
# Run as Administrator
.\scripts\setup_scheduled_task.ps1

# Custom time
.\scripts\setup_scheduled_task.ps1 -Time "07:30"
```

**Parameters:**
- `-Time` - Time to run (default: 08:00)
- `-PythonPath` - Path to Python executable (default: python)
- `-TaskName` - Task name (default: "WIP Daily Email Report - ExcedeBackend")

**What it does:**
- Creates scheduled task to run every weekday
- Executes `send_wip_emails.py --all`
- Runs as current user
- Allows starting if on battery
- Requires network connection

## Testing

**Manual test:**
```bash
python scripts/send_wip_emails.py --all --dry-run
```

**Test scheduled task:**
```powershell
Start-ScheduledTask -TaskName "WIP Daily Email Report - ExcedeBackend"
```

## Requirements

Before running scripts:

1. **Configure .env** - Copy `.env.example` to `.env` and fill in SMTP settings
2. **Create branch_emails.json** - Map branches to recipient emails
3. **Install dependencies** - `pip install pandas reportlab`

## Documentation

See [docs/WIP_REPORTS.md](../docs/WIP_REPORTS.md) for complete documentation.

# Migration Guide: Excede_Client → ExcedeBackend

This guide will help you migrate from the old `Excede_Client` scripts to the new ExcedeBackend API.

## Overview

**Old Setup (Excede_Client):**
- Python scripts run directly via Windows Task Scheduler
- Manual file management with PowerShell promotion scripts
- Standalone CLI tools
- Hand-written models

**New Setup (ExcedeBackend):**
- FastAPI backend with REST API endpoints
- Built-in file promotion service
- Auto-generated SDK models
- Web-accessible services
- Better error handling and logging

---

## 1. Sales Reports Migration

### Old Way (Excede_Client)
```powershell
# run_exports.ps1
python src/excede_client/tools/export_sales_by_salesman_history_FACTS.py
python src/excede_client/tools/export_sales_by_customer_history_FACTS.py
./promote_pending.ps1 -Folder "./export_out"
```

### New Way (ExcedeBackend API)
```powershell
# Call API endpoint
$body = @{
    start_date = "2024-01-01T00:00:00"
    end_date = "2024-12-31T23:59:59"
    branch_201 = "201"
    roles = @(612, 620, 626, 631)
    posted_only = $true
    use_pending = $true
    auto_promote = $false
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://localhost:8000/api/v1/reports/sales/salesman" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"

Write-Host "Report generated: $($response.output_path)"
Write-Host "Rows: $($response.row_count)"

# Promote the file
$filename = [System.IO.Path]::GetFileName($response.output_path) -replace '\.pending$', ''
Invoke-RestMethod -Uri "http://localhost:8000/api/v1/reports/sales/promote/$filename" -Method POST
```

---

## 2. Scheduled Tasks Migration

### Setting Up Windows Task Scheduler

#### Option A: Direct API Calls (Recommended)

Create: `scripts/scheduled_sales_report.ps1`

```powershell
#Requires -Version 7.0

param(
    [Parameter(Mandatory=$false)]
    [string]$ApiBaseUrl = "http://localhost:8000",

    [Parameter(Mandatory=$false)]
    [string]$ReportType = "salesman",  # or "customer"

    [Parameter(Mandatory=$false)]
    [int]$MonthsBack = 1
)

$ErrorActionPreference = "Stop"

# Calculate date range (last month)
$endDate = (Get-Date).AddMonths(-1)
$startDate = $endDate.AddMonths(-$MonthsBack).AddDays(1)

$body = @{
    start_date = $startDate.ToString("yyyy-MM-ddT00:00:00")
    end_date = $endDate.ToString("yyyy-MM-ddT23:59:59")
    branch_201 = "201"
    roles = @(612, 620, 626, 631)
    posted_only = $true
    use_pending = $true
    auto_promote = $true  # Auto-promote when done
} | ConvertTo-Json

try {
    Write-Host "[$(Get-Date)] Starting $ReportType report generation..."

    $response = Invoke-RestMethod `
        -Uri "$ApiBaseUrl/api/v1/reports/sales/$ReportType" `
        -Method POST `
        -Body $body `
        -ContentType "application/json" `
        -TimeoutSec 600

    Write-Host "[$(Get-Date)] ✓ Report completed"
    Write-Host "  Output: $($response.output_path)"
    Write-Host "  Employees: $($response.employee_count)"
    Write-Host "  Rows: $($response.row_count)"
    Write-Host "  Promoted: $($response.promoted)"

    exit 0
} catch {
    Write-Error "[$(Get-Date)] ✗ Report failed: $_"
    exit 1
}
```

#### Create Windows Task Scheduler Entry:

```powershell
# setup_scheduled_sales_reports.ps1

$action = New-ScheduledTaskAction `
    -Execute "pwsh.exe" `
    -Argument "-NoProfile -ExecutionPolicy Bypass -File `"C:\NextGenProjects\ExcedeBackend\scripts\scheduled_sales_report.ps1`" -ReportType salesman"

$trigger = New-ScheduledTaskTrigger -Daily -At 6:00AM

$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RunOnlyIfNetworkAvailable

$principal = New-ScheduledTaskPrincipal `
    -UserId "SYSTEM" `
    -LogonType ServiceAccount `
    -RunLevel Highest

Register-ScheduledTask `
    -TaskName "ExcedeBackend - Sales Report (Salesman)" `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Principal $principal `
    -Description "Generate daily sales by salesman report via ExcedeBackend API"

Write-Host "✓ Scheduled task created successfully"
```

#### Option B: Using Background Service (Advanced)

For long-running or complex jobs, use the FastAPI backend as a Windows service:

```powershell
# Install backend as Windows service (requires NSSM or similar)
nssm install ExcedeBackend "C:\NextGenProjects\ExcedeBackend\.venv\Scripts\python.exe"
nssm set ExcedeBackend AppParameters "C:\NextGenProjects\ExcedeBackend\run_production.py"
nssm set ExcedeBackend AppDirectory "C:\NextGenProjects\ExcedeBackend"
nssm set ExcedeBackend DisplayName "Excede Backend API"
nssm set ExcedeBackend Description "FastAPI backend for Excede integration"
nssm set ExcedeBackend Start SERVICE_AUTO_START

# Start the service
nssm start ExcedeBackend
```

Then schedule API calls as above.

---

## 3. Endpoint Reference

### Sales Reports

| Old Script | New Endpoint | Method |
|------------|--------------|--------|
| `export_sales_by_salesman_history_FACTS.py` | `/api/v1/reports/sales/salesman` | POST |
| `export_sales_by_customer_history_FACTS.py` | `/api/v1/reports/sales/customer` | POST |
| `promote_pending.ps1` | `/api/v1/reports/sales/promote/{filename}` | POST |
| (none) | `/api/v1/reports/sales/pending` | GET |

### Request Body Example

```json
{
  "start_date": "2024-01-01T00:00:00",
  "end_date": "2024-12-31T23:59:59",
  "branch_201": "201",
  "roles": [612, 620, 626, 631],
  "posted_only": true,
  "output_format": "csv",
  "use_pending": true,
  "auto_promote": false
}
```

### Response Example

```json
{
  "report_type": "salesman",
  "period_start": "2024-01-01",
  "period_end": "2024-12-31",
  "employee_count": 15,
  "row_count": 180,
  "output_path": "reports/sales_by_salesman/sales_by_salesman_20240101-20241231_143022.csv.pending",
  "promoted": false,
  "errors": []
}
```

---

## 4. Environment Variables

### Old (.env in Excede_Client)
```bash
EXCEDE_BASE_URL=https://api.excede.com
EXCEDE_CLIENT_ID=your_client_id
EXCEDE_CLIENT_SECRET=your_secret
RPT_OUT=./export_out
RPT_START=2024-01-01
RPT_END=2024-12-31
```

### New (.env in ExcedeBackend)
```bash
# Excede API
EXCEDE_BASE_URL=https://api.excede.com
EXCEDE_CLIENT_ID=your_client_id
EXCEDE_CLIENT_SECRET=your_secret

# Backend API
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,http://localhost:8000

# Reports (optional - can override via API)
DEFAULT_BRANCH_201=201
DEFAULT_REPORT_ROLES=612,620,626,631
```

---

## 5. File Promotion

### Old Way
```powershell
./promote_pending.ps1 -Folder "./export_out" -TimeoutPerFileSec 60
```

### New Way (Built-in)

#### Automatic (in API request):
```json
{
  "use_pending": true,
  "auto_promote": true  // Automatically promotes when done
}
```

#### Manual (via API):
```powershell
# List pending files
$pending = Invoke-RestMethod -Uri "http://localhost:8000/api/v1/reports/sales/pending?folder=reports"
$pending.pending_files

# Promote specific file
Invoke-RestMethod -Uri "http://localhost:8000/api/v1/reports/sales/promote/sales_by_salesman_20240101.csv" -Method POST

# Or use Python service directly
python -c "
from pathlib import Path
from app.services.file_promotion_service import FilePromotionService
promoter = FilePromotionService()
promoter.promote_folder(Path('reports'), '*.pending')
"
```

---

## 6. Testing the Migration

### Step 1: Start the Backend
```bash
cd C:\NextGenProjects\ExcedeBackend
.venv\Scripts\activate
python run_production.py
```

### Step 2: Test API Endpoint
```powershell
# Quick test with small date range
$testBody = @{
    start_date = "2024-11-01T00:00:00"
    end_date = "2024-11-30T23:59:59"
    branch_201 = "201"
    roles = @(612, 620, 626, 631)
    posted_only = $true
    use_pending = $true
    auto_promote = $false
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/v1/reports/sales/salesman" `
    -Method POST `
    -Body $testBody `
    -ContentType "application/json"
```

### Step 3: Verify Output
```powershell
# Check pending files
Invoke-RestMethod -Uri "http://localhost:8000/api/v1/reports/sales/pending"

# Check logs
Get-Content logs/backend_stdout.log -Tail 50
```

### Step 4: Test Promotion
```powershell
# Promote a pending file
$filename = "sales_by_salesman_20241101-20241130_123456.csv"
Invoke-RestMethod -Uri "http://localhost:8000/api/v1/reports/sales/promote/$filename" -Method POST
```

---

## 7. Monitoring & Logging

### View Logs
```powershell
# Real-time monitoring
Get-Content -Path "C:\NextGenProjects\ExcedeBackend\logs\backend_stdout.log" -Wait -Tail 50

# Filter for errors
Get-Content -Path "C:\NextGenProjects\ExcedeBackend\logs\backend_stderr.log" | Select-String "ERROR"
```

### API Health Check
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/health"
# Returns: {"status":"healthy","service":"excede-backend"}
```

---

## 8. Rollback Plan

If you need to temporarily revert to old scripts:

1. Keep `Excede_Client` folder for 30 days
2. Old scheduled tasks still available as backup
3. Both systems can run in parallel during transition
4. Old PowerShell scripts still functional

---

## 9. Benefits of New System

✅ **Better Error Handling**
- Detailed error responses
- Automatic retries
- Structured logging

✅ **Web Accessible**
- Can trigger reports from anywhere
- REST API for integrations
- JSON responses for automation

✅ **Better Monitoring**
- Health checks
- Real-time status
- Pending file listing

✅ **Type Safety**
- Pydantic validation
- Auto-generated SDK models
- Consistent DTOs

✅ **Scalability**
- Background task support
- Async processing
- Multiple workers

---

## 10. Next Steps

1. ✅ Test new API endpoints locally
2. ✅ Update scheduled tasks to use API
3. ✅ Monitor for 1-2 weeks alongside old system
4. ✅ Disable old scheduled tasks
5. ✅ Archive `Excede_Client` folder

---

## Support

- API Documentation: http://localhost:8000/docs
- Logs: `C:\NextGenProjects\ExcedeBackend\logs\`
- Issues: Create a note in project documentation

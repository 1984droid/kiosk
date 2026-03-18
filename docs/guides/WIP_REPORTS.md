# WIP (Work In Progress) Reports

Automated system for generating and emailing Work-in-Progress reports to branch managers.

## Overview

The WIP reporting system fetches open service orders from Excede, generates PDF reports by branch, and emails them to configured recipients. It's integrated directly into the ExcedeBackend API.

## Architecture

```
┌─────────────────┐
│ ExcedeBackend   │
│   Services      │
├─────────────────┤
│ WIPService      │ ← Fetches & transforms data
│ PDFGenerator    │ ← Creates PDF reports
│ EmailService    │ ← Sends emails
└────────┬────────┘
         │
         ├─→ /api/v1/wip/data     (API endpoint)
         ├─→ /api/v1/wip/stats    (API endpoint)
         └─→ send_wip_emails.py   (CLI script)
```

## Features

- **Automated Daily Emails** - Schedule via Windows Task Scheduler
- **PDF Generation** - Professional reports with branch statistics
- **Flexible Recipients** - Per-branch email mapping
- **Statistics** - Summary metrics included in email body
- **Consolidation** - Combine multiple branches into one email
- **Dry Run Mode** - Test without sending emails

## Quick Start

### 1. Configure Environment

Copy the example file and edit:
```bash
cd C:\NextGenProjects\ExcedeBackend
copy .env.example .env
notepad .env
```

Required settings:
```
API_SMTP_USER=your_email@example.com
API_SMTP_PASSWORD=your_password
API_WIP_PREPARED_BY=Your Name
```

### 2. Configure Branch Emails

Create `branch_emails.json`:
```json
{
  "140": ["manager140@example.com"],
  "170": ["manager170@example.com"],
  "190": ["manager190@example.com"]
}
```

### 3. Test Manually

```bash
# Test without sending emails
python scripts/send_wip_emails.py --all --dry-run

# Send to specific branches
python scripts/send_wip_emails.py --branches 140,170

# Send to all branches
python scripts/send_wip_emails.py --all
```

### 4. Setup Automated Schedule

```powershell
# Open PowerShell as Administrator
cd C:\NextGenProjects\ExcedeBackend
.\scripts\setup_scheduled_task.ps1
```

This creates a task that runs every weekday at 8:00 AM.

## Usage

### Command Line

**Send to all branches:**
```bash
python scripts/send_wip_emails.py --all
```

**Send to specific branches:**
```bash
python scripts/send_wip_emails.py --branches 140,170,190
```

**Override recipients:**
```bash
python scripts/send_wip_emails.py --branches 140 --to manager@example.com
```

**Add CC/BCC:**
```bash
python scripts/send_wip_emails.py --all --cc supervisor@example.com --bcc archive@example.com
```

**Dry run (test without sending):**
```bash
python scripts/send_wip_emails.py --all --dry-run
```

**Custom output directory:**
```bash
python scripts/send_wip_emails.py --all --output-dir D:\Reports\WIP
```

**Include invoiced orders:**
```bash
python scripts/send_wip_emails.py --all --no-exclude-dated
```

**Accurate tech counts (slower):**
```bash
python scripts/send_wip_emails.py --all --accurate-techs
```

### API Endpoints

**Get WIP data:**
```bash
curl -H "X-API-Key: your_api_key" \
  http://localhost:8000/api/v1/wip/data?limit=500
```

**Get statistics:**
```bash
curl -H "X-API-Key: your_api_key" \
  http://localhost:8000/api/v1/wip/stats
```

**Filter by branch:**
```bash
curl -H "X-API-Key: your_api_key" \
  http://localhost:8000/api/v1/wip/data?branch_id=140
```

## Configuration

### Environment Variables

All configuration is done via `.env` file with `API_` prefix:

| Variable | Default | Description |
|----------|---------|-------------|
| `API_SMTP_HOST` | smtp.office365.com | SMTP server hostname |
| `API_SMTP_PORT` | 587 | SMTP server port |
| `API_SMTP_USER` | *(required)* | Email username |
| `API_SMTP_PASSWORD` | *(required)* | Email password |
| `API_SMTP_TLS` | true | Use STARTTLS |
| `API_WIP_SENDER_NAME` | WIP Reports | From name in emails |
| `API_WIP_SUBJECT_TEMPLATE` | Branch {brn} Work-in-Progress | Email subject |
| `API_WIP_BODY_TEMPLATE` | *(see example)* | Email body text |
| `API_WIP_PREPARED_BY` | Josh Vanderlaan | Name on PDF footer |

### Branch Email Mapping

Create `branch_emails.json` in project root:

```json
{
  "branch_id": ["email1@example.com", "email2@example.com"],
  "140": ["manager140@example.com"],
  "170": ["manager170@example.com", "supervisor@example.com"]
}
```

You can also use YAML:
```yaml
# branch_emails.yaml
140:
  - manager140@example.com
170:
  - manager170@example.com
  - supervisor@example.com
```

## Output Structure

```
wip_output/
├── pdfs/
│   ├── Brn_140.pdf
│   ├── Brn_170.pdf
│   └── Brn_190.pdf
├── email_bodies/
│   ├── email_body_all.txt
│   ├── email_body_Brn_140.txt
│   └── email_body_Brn_170.txt
└── csv/
    └── summary_20250120_083045.csv
```

## Scheduled Task

### Setup

```powershell
# Default: Weekdays at 8:00 AM
.\scripts\setup_scheduled_task.ps1

# Custom time
.\scripts\setup_scheduled_task.ps1 -Time "07:30"
```

### Management

**Test task manually:**
```powershell
Start-ScheduledTask -TaskName "WIP Daily Email Report - ExcedeBackend"
```

**Check status:**
```powershell
Get-ScheduledTask -TaskName "WIP Daily Email Report - ExcedeBackend" | Get-ScheduledTaskInfo
```

**View in Task Scheduler:**
```powershell
taskschd.msc
```

**Disable task:**
```powershell
Disable-ScheduledTask -TaskName "WIP Daily Email Report - ExcedeBackend"
```

**Enable task:**
```powershell
Enable-ScheduledTask -TaskName "WIP Daily Email Report - ExcedeBackend"
```

### Logs

The scheduled task logs output to Windows Event Log. To view:

1. Open Event Viewer (eventvwr.msc)
2. Navigate to: Task Scheduler Library
3. Find the WIP task
4. View History tab

Or check via PowerShell:
```powershell
Get-WinEvent -LogName "Microsoft-Windows-TaskScheduler/Operational" |
  Where-Object { $_.Message -like "*WIP Daily Email*" } |
  Select-Object -First 10
```

## Email Features

### Statistics in Email

By default, emails include:
- Number of open ROs
- Total labor and parts amounts
- Average revenue per RO
- Average days since last update
- Percentage of ROs with no tech assigned

Disable with `--no-stats`

### Consolidation

By default, branches with the same recipients receive ONE email with multiple PDFs.

Example: If branches 140 and 170 both send to "manager@example.com", one email with both PDFs is sent.

Disable with `--no-consolidate` to send separate emails per branch.

### Excluding Invoiced Orders

By default, service orders with invoice dates are excluded (they're closed).

Include them with `--no-exclude-dated`

## Troubleshooting

### "No open service orders found"

- Check if Excede has open service orders
- Try with `--no-exclude-dated` to include invoiced orders
- Check API connectivity

### "No email recipients configured"

- Create `branch_emails.json` in project root
- Or use `--to` to override recipients

### "SMTP authentication failed"

- Verify `API_SMTP_USER` and `API_SMTP_PASSWORD` in `.env`
- Check that email account allows SMTP access
- For Office 365, may need app password

### "Branch X not found in mapping"

- Add branch to `branch_emails.json`
- Or use `--to` to send to all branches

### Scheduled task not running

1. Check task is enabled: `Get-ScheduledTask`
2. View task history in Task Scheduler
3. Verify `.env` file exists in working directory
4. Test manually: `Start-ScheduledTask`

### PDF generation fails

- Check ReportLab is installed: `pip install reportlab`
- Verify pandas is installed: `pip install pandas`
- Check write permissions on output directory

## Development

### Running Tests

```bash
# Install dev dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/test_wip_service.py
```

### Adding New Features

The WIP system is organized into services:

- **`app/services/wip_service.py`** - Data fetching & transformation
- **`app/services/pdf_generator.py`** - PDF creation
- **`app/services/email_service.py`** - Email delivery
- **`app/api/v1/wip.py`** - API endpoints

## Integration Examples

### Calling from Python

```python
from app.deps import get_wip_service, get_excede_gateway, get_meta_service, get_service_orders_service

# Initialize services
gateway = get_excede_gateway()
meta = get_meta_service(gateway)
service_orders = get_service_orders_service(gateway, meta)
wip_service = get_wip_service(gateway, meta, service_orders)

# Fetch data
rows = wip_service.fetch_open_orders_summary(limit=500)
df = wip_service.transform_to_dataframe(rows)

# Generate stats
stats = wip_service.generate_branch_stats(df)
```

### Calling API from External System

```python
import requests

response = requests.get(
    "http://localhost:8000/api/v1/wip/data",
    headers={"X-API-Key": "your_api_key"},
    params={"limit": 500}
)

data = response.json()
```

## Support

For issues or questions:
- Check ExcedeBackend logs: Look for WIP-related errors
- Review scheduled task history
- Contact: joshv@advfleet.com

# ExcedeBackend Scripts

Utility scripts for ExcedeBackend operations.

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

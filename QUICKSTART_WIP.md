# WIP Reports - Quick Start Guide

python scripts\send_wip_emails.py --branches 170, 190 --to teegardin@advfleet.com

Get automated WIP email reports running in 5 minutes.

## Prerequisites

- ExcedeBackend API running (or will run from script)
- Python 3.10+ installed
- Email account with SMTP access

## Step 1: Configure SMTP Settings (2 min)

Edit `.env`:
```bash
notepad .env
```

Add these lines:
```
API_SMTP_USER=your_email@example.com
API_SMTP_PASSWORD=your_email_password
API_WIP_PREPARED_BY=Your Name
```

## Step 2: Configure Branch Emails (1 min)

Create `branch_emails.json`:
```json
{
  "140": ["manager140@example.com"],
  "170": ["manager170@example.com"],
  "190": ["manager190@example.com"]
}
```

Replace branch numbers and emails with your actual branches and recipients.

## Step 3: Test It (1 min)

```bash
# Dry run (no emails sent)
python scripts\send_wip_emails.py --all --dry-run
```

If you see:
- "Fetching open service orders..." ✓
- "Generated X PDFs" ✓
- "[DRY-RUN] Would send..." ✓

You're ready! Remove `--dry-run` to actually send:

```bash
python scripts\send_wip_emails.py --all
```

## Step 4: Automate It (1 min)

Open PowerShell as Administrator:
```powershell
cd C:\NextGenProjects\ExcedeBackend
.\scripts\setup_scheduled_task.ps1
```

Done! WIP reports will now email automatically every weekday at 8 AM.

## Common Issues

### "ERROR fetching service orders"

ExcedeBackend needs to be running. Either:
- Start it: `uvicorn app.main:app`
- Or the script will use services directly (no API needed)

### "No email recipients configured"

Create `branch_emails.json` with your branches and emails.

### "SMTP authentication failed"

- Check `API_SMTP_USER` and `API_SMTP_PASSWORD` in `.env`
- For Office 365, you may need an "app password" instead of your regular password

## Next Steps

- **Customize Time**: `.\scripts\setup_scheduled_task.ps1 -Time "07:30"`
- **Test Scheduled Task**: `Start-ScheduledTask -TaskName "WIP Daily Email Report - ExcedeBackend"`
- **View Full Docs**: [docs/WIP_REPORTS.md](docs/WIP_REPORTS.md)

## Manual Sending

When managers ask for an updated WIP:

```bash
# All branches
python scripts\send_wip_emails.py --all

# Specific branches
python scripts\send_wip_emails.py --branches 140,170

# Override recipients
python scripts\send_wip_emails.py --branches 140 --to manager@example.com
```

## Output

PDFs and CSVs are saved to `wip_output/`:
```
wip_output/
├── pdfs/           # Branch PDFs
├── email_bodies/   # Statistics text
└── csv/            # Data exports
```

## Support

Having trouble? Check [docs/WIP_REPORTS.md](docs/WIP_REPORTS.md) or contact joshv@advfleet.com

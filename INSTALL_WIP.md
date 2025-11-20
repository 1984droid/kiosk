# WIP System Installation Guide

Quick guide to install and configure the WIP reporting system.

## Step 1: Install Dependencies (1 minute)

```bash
cd C:\NextGenProjects\ExcedeBackend

# Install required packages
pip install pandas reportlab fastapi uvicorn pydantic pydantic-settings httpx python-dotenv

# Or install all at once
pip install -r requirements.txt

# Install Excede SDK
pip install -e ./excede_sdk
```

## Step 2: Configure Environment (2 minutes)

```bash
# Copy example file
copy .env.example .env

# Edit configuration
notepad .env
```

**Required settings in .env:**

```ini
# Excede Connection (required)
USERNAME=your_excede_username
PASSWORD=your_excede_password
SERVER=your_excede_server
PORT=8080

# API Security (required)
API_KEY=your_secure_api_key_here

# SMTP Email (required for WIP emails)
API_SMTP_USER=your_email@example.com
API_SMTP_PASSWORD=your_email_password

# WIP Settings (optional - has defaults)
API_WIP_SENDER_NAME=WIP Reports
API_WIP_PREPARED_BY=Your Name
```

## Step 3: Configure Branch Emails (1 minute)

```bash
# Copy example file
copy branch_emails.json branch_emails.json

# Edit configuration
notepad branch_emails.json
```

**Example branch_emails.json:**

```json
{
  "140": ["manager140@example.com"],
  "170": ["manager170@example.com", "supervisor@example.com"],
  "190": ["manager190@example.com"]
}
```

Replace with your actual:
- Branch IDs (as strings)
- Manager email addresses

## Step 4: Verify Setup (30 seconds)

```bash
python scripts/test_wip_setup.py
```

All checks should show `[OK]`. If not, fix the reported issues.

## Step 5: Test WIP System (1 minute)

```bash
# Test without sending emails
python scripts/send_wip_emails.py --all --dry-run
```

You should see:
- ✓ Fetching open service orders
- ✓ Generated X PDFs
- ✓ [DRY-RUN] Would send...

## Step 6: Send First WIP Report (30 seconds)

```bash
# Actually send emails
python scripts/send_wip_emails.py --all
```

Check your inbox for the WIP PDF!

## Step 7: Setup Automation (1 minute)

Open PowerShell as Administrator:

```powershell
cd C:\NextGenProjects\ExcedeBackend
.\scripts\setup_scheduled_task.ps1
```

Done! WIP reports will now send automatically every weekday at 8:00 AM.

## Troubleshooting

### "No module named 'reportlab'"

```bash
pip install reportlab
```

### "No module named 'pandas'"

```bash
pip install pandas
```

### "API_SMTP_USER not set"

Edit `.env` and add your email credentials:
```
API_SMTP_USER=your_email@example.com
API_SMTP_PASSWORD=your_password
```

### "branch_emails.json not found"

```bash
copy branch_emails.json branch_emails.json
notepad branch_emails.json
```

### "SMTP authentication failed"

For Office 365:
1. Go to https://account.microsoft.com/security
2. Create an "App Password"
3. Use that instead of your regular password

### "No open service orders found"

This is normal if there are no open orders. The system is working correctly.

## Quick Reference

**Test setup:**
```bash
python scripts/test_wip_setup.py
```

**Send WIP (dry run):**
```bash
python scripts/send_wip_emails.py --all --dry-run
```

**Send WIP (actual):**
```bash
python scripts/send_wip_emails.py --all
```

**Specific branches:**
```bash
python scripts/send_wip_emails.py --branches 140,170,190
```

**Test scheduled task:**
```powershell
Start-ScheduledTask -TaskName "WIP Daily Email Report - ExcedeBackend"
```

## Next Steps

- Review [QUICKSTART_WIP.md](QUICKSTART_WIP.md) for usage examples
- Read [docs/WIP_REPORTS.md](docs/WIP_REPORTS.md) for complete documentation
- Check [README.md](README.md) for API documentation

## Support

If you encounter issues:
1. Run `python scripts/test_wip_setup.py` to diagnose
2. Check logs in console output
3. Review [docs/WIP_REPORTS.md](docs/WIP_REPORTS.md) troubleshooting section
4. Contact: joshv@advfleet.com

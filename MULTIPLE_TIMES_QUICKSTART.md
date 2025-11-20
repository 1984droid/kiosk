# Quick Start: Send WIP at Multiple Times

Send WIP reports to different people at different times throughout the day.

## The Easy Way (Recommended)

### 1. Create Your Schedule File (2 minutes)

```bash
copy branch_emails_scheduled.json.example branch_emails_scheduled.json
notepad branch_emails_scheduled.json
```

**Configure your groups:**
```json
{
  "groups": {
    "morning": {
      "time": "08:00",
      "description": "Branch Managers",
      "branches": {
        "140": ["manager140@example.com"],
        "170": ["manager170@example.com"]
      }
    },
    "midday": {
      "time": "12:00",
      "description": "Supervisors",
      "branches": {
        "140": ["supervisor140@example.com"],
        "170": ["supervisor170@example.com"]
      }
    },
    "afternoon": {
      "time": "15:00",
      "description": "Corporate Office",
      "branches": {
        "140": ["corpoffice@example.com"],
        "170": ["corpoffice@example.com"]
      }
    }
  }
}
```

### 2. Test Each Group (1 minute)

```bash
python scripts\send_wip_emails_scheduled.py --group morning --dry-run
python scripts\send_wip_emails_scheduled.py --group midday --dry-run
python scripts\send_wip_emails_scheduled.py --group afternoon --dry-run
```

### 3. Setup Automation (1 minute)

**Run PowerShell as Administrator:**
```powershell
cd C:\NextGenProjects\ExcedeBackend
.\scripts\setup_multiple_schedules.ps1
```

**Done!** 3 scheduled tasks created:
- Morning group → 8:00 AM
- Midday group → 12:00 PM
- Afternoon group → 3:00 PM

## The Simple Way (Alternative)

### 1. Create 3 Mapping Files

**`branch_emails_morning.json`:**
```json
{
  "140": ["manager140@example.com"],
  "170": ["manager170@example.com"]
}
```

**`branch_emails_midday.json`:**
```json
{
  "140": ["supervisor140@example.com"],
  "170": ["supervisor170@example.com"]
}
```

**`branch_emails_afternoon.json`:**
```json
{
  "140": ["corpoffice@example.com"],
  "170": ["corpoffice@example.com"]
}
```

### 2. Create 3 Scheduled Tasks

**Run PowerShell as Administrator:**
```powershell
# Morning task (8 AM)
$Action = New-ScheduledTaskAction `
    -Execute "python" `
    -Argument "scripts\send_wip_emails.py --all --mapping branch_emails_morning.json" `
    -WorkingDirectory "C:\NextGenProjects\ExcedeBackend"

$Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At "08:00"

$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries

Register-ScheduledTask -TaskName "WIP Morning" -Action $Action -Trigger $Trigger -Settings $Settings


# Midday task (12 PM)
$Action = New-ScheduledTaskAction `
    -Execute "python" `
    -Argument "scripts\send_wip_emails.py --all --mapping branch_emails_midday.json" `
    -WorkingDirectory "C:\NextGenProjects\ExcedeBackend"

$Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At "12:00"

Register-ScheduledTask -TaskName "WIP Midday" -Action $Action -Trigger $Trigger -Settings $Settings


# Afternoon task (3 PM)
$Action = New-ScheduledTaskAction `
    -Execute "python" `
    -Argument "scripts\send_wip_emails.py --all --mapping branch_emails_afternoon.json" `
    -WorkingDirectory "C:\NextGenProjects\ExcedeBackend"

$Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At "15:00"

Register-ScheduledTask -TaskName "WIP Afternoon" -Action $Action -Trigger $Trigger -Settings $Settings
```

## Which Approach to Use?

| If you want... | Use this approach |
|----------------|-------------------|
| One organized file | **Easy Way** (branch_emails_scheduled.json) |
| Simpler separate files | **Simple Way** (3 separate JSON files) |
| Better organization | **Easy Way** |
| Less to maintain | **Easy Way** |
| Quick and straightforward | **Simple Way** |

**Recommendation:** Use the **Easy Way** (scheduled script) if you're setting up 3+ different times.

## Testing

**Test without sending:**
```bash
# Easy Way
python scripts\send_wip_emails_scheduled.py --group morning --dry-run

# Simple Way
python scripts\send_wip_emails.py --all --mapping branch_emails_morning.json --dry-run
```

**Test scheduled task:**
```powershell
Start-ScheduledTask -TaskName "WIP Morning - Managers"
```

## View Your Tasks

```powershell
# See all WIP tasks
Get-ScheduledTask | Where-Object { $_.TaskName -like "WIP*" }

# Check when tasks will run
Get-ScheduledTask -TaskName "WIP Morning - Managers" | Get-ScheduledTaskInfo
```

## Common Scenarios

### Scenario 1: Managers at 8 AM, Corporate at 3 PM

**Easy Way:**
```json
{
  "groups": {
    "managers": {
      "time": "08:00",
      "branches": {
        "140": ["mgr140@example.com"],
        "170": ["mgr170@example.com"]
      }
    },
    "corporate": {
      "time": "15:00",
      "branches": {
        "140": ["corp@example.com"],
        "170": ["corp@example.com"]
      }
    }
  }
}
```

### Scenario 2: Different Branches at Different Times

Morning - Only busy branches 140 & 170:
```json
"morning": {
  "branches": {
    "140": ["mgr@example.com"],
    "170": ["mgr@example.com"]
  }
}
```

Afternoon - All branches:
```json
"afternoon": {
  "branches": {
    "140": ["corp@example.com"],
    "170": ["corp@example.com"],
    "190": ["corp@example.com"],
    "199": ["corp@example.com"]
  }
}
```

### Scenario 3: Same Recipients, Different Subject Lines

Use Simple Way with custom subjects:
```bash
# Morning
python scripts\send_wip_emails.py --all --mapping branch_emails_morning.json

# Afternoon - different subject via env var
$env:API_WIP_SUBJECT_TEMPLATE = "End of Day WIP - Branch {brn}"
python scripts\send_wip_emails.py --all --mapping branch_emails_afternoon.json
```

## Troubleshooting

### "Group not found"
- Check spelling in `branch_emails_scheduled.json`
- Verify JSON is valid (no trailing commas)

### Task not running
- Ensure task is enabled: `Get-ScheduledTask`
- Run manually: `Start-ScheduledTask -TaskName "WIP Morning - Managers"`
- Check Event Viewer logs

### Wrong people receiving emails
- Run with `--dry-run` to verify recipients
- Check mapping file has correct emails

## Full Documentation

- **Complete guide:** [docs/WIP_MULTIPLE_SCHEDULES.md](docs/WIP_MULTIPLE_SCHEDULES.md)
- **General WIP docs:** [docs/WIP_REPORTS.md](docs/WIP_REPORTS.md)
- **Installation:** [INSTALL_WIP.md](INSTALL_WIP.md)

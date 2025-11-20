# WIP Reports - Multiple Time Schedules

Send WIP reports to different recipients at different times throughout the day.

## Overview

You can configure the WIP system to send reports to different groups of people at different times. For example:
- **8:00 AM** → Branch managers
- **12:00 PM** → Supervisors
- **3:00 PM** → Corporate office

## Quick Setup

### 1. Create Scheduled Mapping File

Copy the example:
```bash
copy branch_emails_scheduled.json.example branch_emails_scheduled.json
```

Edit `branch_emails_scheduled.json`:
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

### 2. Setup Automated Schedules

Run as Administrator:
```powershell
.\scripts\setup_multiple_schedules.ps1
```

This creates 3 scheduled tasks:
- **WIP Morning - Managers** (8:00 AM)
- **WIP Midday - Supervisors** (12:00 PM)
- **WIP Afternoon - Corporate** (3:00 PM)

Done! WIP reports will send to different groups automatically.

## Manual Testing

Test each group individually:

```bash
# Test morning group
python scripts\send_wip_emails_scheduled.py --group morning --dry-run

# Test midday group
python scripts\send_wip_emails_scheduled.py --group midday --dry-run

# Test afternoon group
python scripts\send_wip_emails_scheduled.py --group afternoon --dry-run

# Test all groups at once
python scripts\send_wip_emails_scheduled.py --all-groups --dry-run
```

## Configuration Details

### Mapping File Structure

```json
{
  "groups": {
    "group_name": {
      "time": "HH:MM",              // Schedule time (for reference)
      "description": "...",          // Human-readable description
      "branches": {
        "branch_id": ["email@example.com", ...]
      }
    }
  }
}
```

### Group Properties

- **`time`** - Reference only, actual schedule time set in Task Scheduler
- **`description`** - Shows in logs and task descriptions
- **`branches`** - Branch ID → list of email addresses

### Multiple Recipients Per Branch

```json
"140": ["manager@example.com", "assistant@example.com", "backup@example.com"]
```

### Same Recipients for Multiple Branches

Emails are automatically consolidated:
```json
"afternoon": {
  "branches": {
    "140": ["corpoffice@example.com"],
    "170": ["corpoffice@example.com"],
    "190": ["corpoffice@example.com"]
  }
}
```
Result: One email with 3 PDFs attached.

## Advanced Usage

### Custom Group Names

You can name groups anything:
```json
{
  "groups": {
    "early_bird": { ... },
    "lunch_update": { ... },
    "end_of_day": { ... }
  }
}
```

Then create tasks for each:
```powershell
$Action = New-ScheduledTaskAction `
    -Execute "python" `
    -Argument "scripts\send_wip_emails_scheduled.py --group early_bird" `
    -WorkingDirectory "C:\NextGenProjects\ExcedeBackend"
```

### Different Branches Per Time

Morning - Only branches 140 and 170:
```json
"morning": {
  "branches": {
    "140": ["manager140@example.com"],
    "170": ["manager170@example.com"]
  }
}
```

Afternoon - All branches including 190:
```json
"afternoon": {
  "branches": {
    "140": ["corpoffice@example.com"],
    "170": ["corpoffice@example.com"],
    "190": ["corpoffice@example.com"]
  }
}
```

### CC and BCC (Coming Soon)

Future enhancement will support per-group CC/BCC:
```json
"morning": {
  "branches": { ... },
  "cc": ["supervisor@example.com"],
  "bcc": ["archive@example.com"]
}
```

## Task Management

### View All WIP Tasks

```powershell
Get-ScheduledTask | Where-Object { $_.TaskName -like "WIP*" }
```

### Test a Specific Task

```powershell
Start-ScheduledTask -TaskName "WIP Morning - Managers"
```

### Check Task Status

```powershell
Get-ScheduledTask -TaskName "WIP Morning - Managers" | Get-ScheduledTaskInfo
```

### Disable a Task

```powershell
Disable-ScheduledTask -TaskName "WIP Midday - Supervisors"
```

### Enable a Task

```powershell
Enable-ScheduledTask -TaskName "WIP Midday - Supervisors"
```

### Remove All WIP Tasks

```powershell
Get-ScheduledTask | Where-Object { $_.TaskName -like "WIP*" } | Unregister-ScheduledTask -Confirm:$false
```

## Alternative: Simple Approach with Multiple Mappings

If you prefer simpler separate files:

### Create 3 Mapping Files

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

### Use Original Script

```bash
# Morning
python scripts\send_wip_emails.py --all --mapping branch_emails_morning.json

# Midday
python scripts\send_wip_emails.py --all --mapping branch_emails_midday.json

# Afternoon
python scripts\send_wip_emails.py --all --mapping branch_emails_afternoon.json
```

### Create Separate Tasks

```powershell
# Morning task
$Action = New-ScheduledTaskAction `
    -Execute "python" `
    -Argument "scripts\send_wip_emails.py --all --mapping branch_emails_morning.json" `
    -WorkingDirectory "C:\NextGenProjects\ExcedeBackend"

$Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At "08:00"

Register-ScheduledTask -TaskName "WIP Morning" -Action $Action -Trigger $Trigger

# Repeat for midday and afternoon...
```

## Comparison: Approaches

| Feature | Scheduled Script | Multiple Mappings |
|---------|-----------------|-------------------|
| Configuration | Single JSON file | Multiple JSON files |
| Group Management | Centralized | Separate files |
| Complexity | Moderate | Simple |
| Maintenance | Update one file | Update multiple files |
| Flexibility | More structured | More straightforward |

**Recommendation:** Use **scheduled script** for better organization if you have 3+ time slots.

## Troubleshooting

### "Group 'morning' not found"

Check your mapping file has the group defined:
```bash
# View groups
python -c "import json; print(list(json.load(open('branch_emails_scheduled.json'))['groups'].keys()))"
```

### Task not running

1. Check task is enabled
2. Verify Python is in PATH
3. Test manually: `Start-ScheduledTask`
4. Check Event Viewer for errors

### Wrong recipients receiving emails

Verify mapping file:
```bash
python scripts\send_wip_emails_scheduled.py --group morning --dry-run
```

Check output shows correct recipients.

### PDFs not generated for group

Ensure branches in group have open service orders:
```bash
# Check via API
curl -H "X-API-Key: your_key" http://localhost:8000/api/v1/wip/data?branch_id=140
```

## Examples

### Example 1: Managers and Corporate Only

```json
{
  "groups": {
    "managers_am": {
      "time": "08:00",
      "description": "Branch Managers",
      "branches": {
        "140": ["manager140@example.com"],
        "170": ["manager170@example.com"]
      }
    },
    "corporate_pm": {
      "time": "16:00",
      "description": "Corporate Office",
      "branches": {
        "140": ["corpoffice@example.com"],
        "170": ["corpoffice@example.com"],
        "190": ["corpoffice@example.com"],
        "199": ["corpoffice@example.com"]
      }
    }
  }
}
```

Create 2 tasks:
```powershell
.\scripts\setup_multiple_schedules.ps1
```
(Edit the script first to remove the midday schedule)

### Example 2: Different Branches at Different Times

Morning - Only busy branches:
```json
"morning": {
  "branches": {
    "140": ["manager140@example.com"],
    "170": ["manager170@example.com"]
  }
}
```

Afternoon - All branches:
```json
"afternoon": {
  "branches": {
    "140": ["manager140@example.com"],
    "170": ["manager170@example.com"],
    "190": ["manager190@example.com"],
    "199": ["corpoffice@example.com"]
  }
}
```

## Support

For questions or issues:
- Test with `--dry-run` first
- Check Task Scheduler logs
- Review [WIP_REPORTS.md](WIP_REPORTS.md) for general troubleshooting

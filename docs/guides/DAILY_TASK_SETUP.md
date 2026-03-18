# Daily Sales Report Task Setup Guide

This guide shows how to set up the automated daily sales report workflow that runs Monday-Friday at 6:30 AM.

## Overview

The workflow performs these steps automatically:
1. **Generate CSV** - Creates sales report via ExcedeBackend API
2. **Upload to OneDrive** - Copies CSV to OneDrive folder
3. **Download Excel** - Gets Excel file from OneDrive
4. **Refresh Data** - Opens Excel and refreshes all data connections
5. **Upload Excel** - Copies refreshed Excel back to OneDrive

## Prerequisites

- ExcedeBackend server running on `http://localhost:8000`
- PowerShell 7+ installed (`pwsh`)
- Microsoft Excel installed (for data refresh)
- OneDrive synced and running
- Administrator access (for creating scheduled task)

## Quick Setup

### 1. Configure OneDrive Paths

Edit `config/daily_sales_report.json` and update these paths:

```json
{
  "onedrive_csv_folder": "C:\\Users\\YourUsername\\OneDrive\\ExcedeSalesReports\\CSV",
  "onedrive_excel_file": "C:\\Users\\YourUsername\\OneDrive\\ExcedeSalesReports\\SalesDashboard.xlsx"
}
```

**Important**: Use double backslashes `\\` in JSON paths!

### 2. Create OneDrive Folder Structure

```
OneDrive/ExcedeSalesReports/
├── CSV/                          # CSV reports go here
└── SalesDashboard.xlsx          # Excel file with data connections
```

### 3. Setup Excel File

Your Excel file needs data connections that point to the CSV folder:

1. Open Excel → **Data** tab → **Get Data** → **From File** → **From Text/CSV**
2. Select the CSV file from your OneDrive CSV folder
3. Load the data into a table
4. The workflow will refresh this connection daily

### 4. Create Scheduled Task

Run PowerShell **as Administrator**:

```powershell
cd C:\NextGenProjects\ExcedeBackend
.\scripts\setup_daily_task.ps1
```

This creates a task named `ExcedeBackend_DailySalesReport` that runs Monday-Friday at 6:30 AM.

## Customization

### Change Run Time

```powershell
.\scripts\setup_daily_task.ps1 -RunTime "07:00"
```

### Use Different Config File

```powershell
.\scripts\setup_daily_task.ps1 -ConfigPath "C:\path\to\custom_config.json"
```

### Change Task Name

```powershell
.\scripts\setup_daily_task.ps1 -TaskName "MySalesReportTask"
```

## Testing

### Test the Workflow Manually

```powershell
pwsh -File .\scripts\daily_sales_report_workflow.ps1
```

### Test the Scheduled Task

```powershell
Start-ScheduledTask -TaskName "ExcedeBackend_DailySalesReport"
```

### Check Task Status

```powershell
Get-ScheduledTask -TaskName "ExcedeBackend_DailySalesReport" | Get-ScheduledTaskInfo
```

### View Logs

Logs are saved to: `C:\NextGenProjects\ExcedeBackend\temp\workflow_YYYYMMDD_HHMMSS.log`

```powershell
Get-ChildItem C:\NextGenProjects\ExcedeBackend\temp\workflow_*.log | Sort-Object LastWriteTime -Descending | Select-Object -First 1 | Get-Content
```

## Troubleshooting

### Task Fails to Run

1. **Check ExcedeBackend is running**:
   ```powershell
   Test-NetConnection localhost -Port 8000
   ```

2. **Check OneDrive is synced**:
   - Right-click OneDrive icon in system tray
   - Verify sync status is "Up to date"

3. **Check permissions**:
   - Task user account has read/write access to OneDrive folders
   - Task is running with "Highest" privileges

4. **View Task Scheduler logs**:
   - Open Task Scheduler → Find task → History tab
   - Or: `Get-WinEvent -LogName "Microsoft-Windows-TaskScheduler/Operational" | Where-Object {$_.Message -like "*ExcedeBackend*"}`

### Excel Refresh Fails

1. **Check Excel is not already open**:
   ```powershell
   Get-Process excel -ErrorAction SilentlyContinue | Stop-Process -Force
   ```

2. **Verify data connections work manually**:
   - Open Excel file
   - Data tab → Refresh All
   - Fix any connection errors before scheduling

3. **Check for stuck Excel processes**:
   ```powershell
   Get-Process excel | Select-Object Id, StartTime, CPU
   ```

### CSV Not Uploading

1. **Check OneDrive folder exists**:
   ```powershell
   Test-Path "C:\Users\Josh\OneDrive\ExcedeSalesReports\CSV"
   ```

2. **Check OneDrive has space**:
   - OneDrive might be paused or out of storage

3. **Manually test file copy**:
   ```powershell
   Copy-Item "test.txt" "C:\Users\Josh\OneDrive\ExcedeSalesReports\CSV\test.txt"
   ```

## File Locations

| File | Purpose | Location |
|------|---------|----------|
| Workflow Script | Main automation script | `scripts/daily_sales_report_workflow.ps1` |
| Setup Script | Creates scheduled task | `scripts/setup_daily_task.ps1` |
| Configuration | OneDrive paths and settings | `config/daily_sales_report.json` |
| Example Config | Template configuration | `config/daily_sales_report.example.json` |
| Logs | Workflow execution logs | `temp/workflow_*.log` |
| CSV Reports | Generated sales reports | `reports/*.csv` |

## Management Commands

### View Task Details
```powershell
Get-ScheduledTask -TaskName "ExcedeBackend_DailySalesReport" | Format-List *
```

### Disable Task
```powershell
Disable-ScheduledTask -TaskName "ExcedeBackend_DailySalesReport"
```

### Enable Task
```powershell
Enable-ScheduledTask -TaskName "ExcedeBackend_DailySalesReport"
```

### Remove Task
```powershell
Unregister-ScheduledTask -TaskName "ExcedeBackend_DailySalesReport" -Confirm:$false
```

### Update Task Schedule
```powershell
# Remove old task
Unregister-ScheduledTask -TaskName "ExcedeBackend_DailySalesReport" -Confirm:$false

# Create new task with different schedule
.\scripts\setup_daily_task.ps1 -RunTime "07:30"
```

## Security Notes

- Task runs with your user account credentials
- Ensure OneDrive folders have appropriate permissions
- Logs may contain sensitive data - review log retention policy
- Excel files should not contain macros (disabled for automation)

## Support

For issues or questions:
1. Check logs in `temp/workflow_*.log`
2. Review Task Scheduler history
3. Test each step manually using the workflow script
4. Verify all prerequisites are met

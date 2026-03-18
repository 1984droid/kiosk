#Requires -Version 5.1 -RunAsAdministrator
<#
.SYNOPSIS
    Setup scheduled task for Excel refresh (runs at 6:45 AM weekdays)

.DESCRIPTION
    Creates a Windows scheduled task that refreshes the Excel workbook
    every weekday (Monday-Friday) at 6:45 AM, 15 minutes after the
    data generation task completes.

    The script will retry up to 10 times with 30-second delays if the
    file is locked by OneDrive or Excel.

.EXAMPLE
    .\setup_excel_refresh_task.ps1

.NOTES
    Requires Administrator privileges to create scheduled tasks.
#>

$ErrorActionPreference = "Stop"

# Configuration
$TaskName = "ExcedeExcelRefresh"
$TaskDescription = "Refresh Excel workbook data connections for monthly sales reports"
$TaskPath = "\Excede\"

# Get the script paths
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$RefreshScript = Join-Path $PSScriptRoot "refresh_excel_only.py"

# Verify script exists
if (-not (Test-Path $RefreshScript)) {
    Write-Host "[ERROR] Refresh script not found: $RefreshScript" -ForegroundColor Red
    exit 1
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Excel Refresh Task Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Task Name:    $TaskName" -ForegroundColor Yellow
Write-Host "Task Path:    $TaskPath" -ForegroundColor Yellow
Write-Host "Schedule:     Weekdays (Mon-Fri) at 6:45 AM" -ForegroundColor Yellow
Write-Host "Script:       $RefreshScript" -ForegroundColor Yellow
Write-Host "Run As:       $env:USERNAME" -ForegroundColor Yellow
Write-Host "Retries:      10 attempts with 30-second delays" -ForegroundColor Yellow
Write-Host ""

# Check if task already exists
$existingTask = Get-ScheduledTask -TaskName $TaskName -TaskPath $TaskPath -ErrorAction SilentlyContinue

if ($existingTask) {
    Write-Host "[WARNING] Task already exists: $TaskPath$TaskName" -ForegroundColor Yellow
    $response = Read-Host "Do you want to replace it? (Y/N)"

    if ($response -ne "Y" -and $response -ne "y") {
        Write-Host "Setup cancelled." -ForegroundColor Yellow
        exit 0
    }

    Write-Host "Removing existing task..." -ForegroundColor Yellow
    Unregister-ScheduledTask -TaskName $TaskName -TaskPath $TaskPath -Confirm:$false
}

# Find Python executable
$pythonPath = (Get-Command python -ErrorAction SilentlyContinue).Source
if (-not $pythonPath) {
    Write-Host "[ERROR] Python not found in PATH" -ForegroundColor Red
    exit 1
}

Write-Host "Using Python: $pythonPath" -ForegroundColor Green

# Create the scheduled task action
$actionArgs = "-u `"$RefreshScript`""

$action = New-ScheduledTaskAction `
    -Execute $pythonPath `
    -Argument $actionArgs `
    -WorkingDirectory $ProjectRoot

# Create the trigger - Weekdays at 6:45 AM
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At "06:45AM"

# Get current user credentials for the task
$principal = New-ScheduledTaskPrincipal `
    -UserId $env:USERNAME `
    -LogonType Interactive `
    -RunLevel Highest

# Create task settings with long timeout for retries
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RunOnlyIfNetworkAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Hours 1) `
    -RestartCount 0 `
    -MultipleInstances IgnoreNew

# Register the scheduled task
Write-Host "Creating scheduled task..." -ForegroundColor Cyan

try {
    $task = Register-ScheduledTask `
        -TaskName $TaskName `
        -TaskPath $TaskPath `
        -Action $action `
        -Trigger $trigger `
        -Principal $principal `
        -Settings $settings `
        -Description $TaskDescription

    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "Task Created Successfully!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Task Details:" -ForegroundColor Yellow
    Write-Host "  Name:        $TaskPath$TaskName"
    Write-Host "  Schedule:    Weekdays at 6:45 AM"
    Write-Host "  Purpose:     Refresh Excel data connections"
    Write-Host "  User:        $env:USERNAME"
    Write-Host "  Status:      $($task.State)"
    Write-Host "  Retries:     10 attempts, 30 seconds between retries"
    Write-Host "  Max Runtime: 1 hour"
    Write-Host ""
    Write-Host "Management Commands:" -ForegroundColor Yellow
    Write-Host "  View task:   Get-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host "  Run now:     Start-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host "  Disable:     Disable-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host "  Enable:      Enable-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host "  Remove:      Unregister-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host ""

    # Prompt to run now
    Write-Host "========================================" -ForegroundColor Cyan
    $runNow = Read-Host "Do you want to test the task now? (Y/N)"

    if ($runNow -eq "Y" -or $runNow -eq "y") {
        Write-Host ""
        Write-Host "Starting task..." -ForegroundColor Cyan
        Start-ScheduledTask -TaskName $TaskName -TaskPath $TaskPath

        Write-Host ""
        Write-Host "Task started! Monitor the log file at:" -ForegroundColor Green
        Write-Host "  $ProjectRoot\temp\excel_refresh_*.log" -ForegroundColor Yellow
        Write-Host ""
        Write-Host "You can also monitor in Task Scheduler:" -ForegroundColor Yellow
        Write-Host "  taskschd.msc" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "The task will retry up to 10 times if Excel is locked." -ForegroundColor Yellow
    }

} catch {
    Write-Host ""
    Write-Host "[ERROR] Failed to create scheduled task: $_" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "NOTE: The Excel refresh task runs at 6:45 AM, 15 minutes after" -ForegroundColor Yellow
Write-Host "      the data generation task (6:30 AM) completes." -ForegroundColor Yellow
exit 0

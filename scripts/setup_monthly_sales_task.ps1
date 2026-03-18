#Requires -Version 5.1 -RunAsAdministrator
<#
.SYNOPSIS
    Setup scheduled task for monthly sales reports (Dec 2024 to Yesterday)

.DESCRIPTION
    Creates a Windows scheduled task that runs the monthly sales report workflow
    every weekday (Monday-Friday) at 6:30 AM.

    The task runs as the current user and generates reports from Dec 1, 2024
    through yesterday's date.

.EXAMPLE
    .\setup_monthly_sales_task.ps1

.NOTES
    Requires Administrator privileges to create scheduled tasks.
#>

$ErrorActionPreference = "Stop"

# Configuration
$TaskName = "ExcedeMonthlyChargeSalesReport"
$TaskDescription = "Generate monthly sales reports (Dec 2024 to Yesterday) and update OneDrive Excel workbook"
$TaskPath = "\Excede\"

# Get the script paths
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$WorkflowScript = Join-Path $PSScriptRoot "sales_report_monthly_workflow.ps1"

# Verify workflow script exists
if (-not (Test-Path $WorkflowScript)) {
    Write-Host "[ERROR] Workflow script not found: $WorkflowScript" -ForegroundColor Red
    exit 1
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Monthly Sales Report - Task Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Task Name:    $TaskName" -ForegroundColor Yellow
Write-Host "Task Path:    $TaskPath" -ForegroundColor Yellow
Write-Host "Schedule:     Weekdays (Mon-Fri) at 6:30 AM" -ForegroundColor Yellow
Write-Host "Date Range:   Dec 1, 2024 to Yesterday" -ForegroundColor Yellow
Write-Host "Script:       $WorkflowScript" -ForegroundColor Yellow
Write-Host "Run As:       $env:USERNAME" -ForegroundColor Yellow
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

# Create the scheduled task action
# Use PowerShell 7 (pwsh) if available, otherwise use PowerShell 5 (powershell)
$pwshPath = (Get-Command pwsh -ErrorAction SilentlyContinue).Source
if (-not $pwshPath) {
    $pwshPath = (Get-Command powershell -ErrorAction SilentlyContinue).Source
    Write-Host "[WARNING] PowerShell 7 (pwsh) not found, using PowerShell 5" -ForegroundColor Yellow
}

$actionArgs = "-NoProfile -ExecutionPolicy Bypass -File `"$WorkflowScript`""

$action = New-ScheduledTaskAction `
    -Execute $pwshPath `
    -Argument $actionArgs `
    -WorkingDirectory $ProjectRoot

# Create the trigger - Weekdays at 6:30 AM
$trigger = New-ScheduledTaskTrigger -Daily -At "06:30AM"

# Get current user credentials for the task
$principal = New-ScheduledTaskPrincipal `
    -UserId $env:USERNAME `
    -LogonType Interactive `
    -RunLevel Highest

# Create task settings
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RunOnlyIfNetworkAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Hours 2) `
    -RestartCount 3 `
    -RestartInterval (New-TimeSpan -Minutes 1)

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
    Write-Host "  Schedule:    Weekdays at 6:30 AM"
    Write-Host "  Date Range:  Dec 1, 2024 to Yesterday"
    Write-Host "  User:        $env:USERNAME"
    Write-Host "  Status:      $($task.State)"
    Write-Host ""
    Write-Host "Management Commands:" -ForegroundColor Yellow
    Write-Host "  View task:   Get-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host "  Run now:     Start-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host "  Disable:     Disable-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host "  Enable:      Enable-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host "  Remove:      Unregister-ScheduledTask -TaskName '$TaskName' -TaskPath '$TaskPath'"
    Write-Host ""

    # Modify trigger to only run on weekdays
    Write-Host "Configuring weekday-only schedule..." -ForegroundColor Cyan

    # Create new trigger with weekdays only
    $newTrigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At "06:30AM"

    # Update the task with new trigger
    Set-ScheduledTask -TaskName $TaskName -TaskPath $TaskPath -Trigger $newTrigger | Out-Null

    Write-Host "Task configured to run Monday-Friday only" -ForegroundColor Green
    Write-Host ""

    # Prompt to run now
    Write-Host "========================================" -ForegroundColor Cyan
    $runNow = Read-Host "Do you want to test the task now? (Y/N)"

    if ($runNow -eq "Y" -or $runNow -eq "y") {
        Write-Host ""
        Write-Host "Starting task..." -ForegroundColor Cyan
        Start-ScheduledTask -TaskName $TaskName -TaskPath $TaskPath

        Write-Host ""
        Write-Host "Task started! Check the temp folder for logs:" -ForegroundColor Green
        Write-Host "  C:\NextGenProjects\ExcedeBackend\temp\monthly_workflow_*.log" -ForegroundColor Yellow
        Write-Host ""
        Write-Host "You can monitor the task in Task Scheduler:" -ForegroundColor Yellow
        Write-Host "  taskschd.msc" -ForegroundColor Cyan
    }

} catch {
    Write-Host ""
    Write-Host "[ERROR] Failed to create scheduled task: $_" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Setup complete!" -ForegroundColor Green
exit 0

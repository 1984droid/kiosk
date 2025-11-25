#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Setup Windows scheduled tasks for ExcedeBackend sales reports

.DESCRIPTION
    Creates scheduled tasks to run sales reports daily via ExcedeBackend API.
    Replaces old Excede_Client scheduled tasks.

.EXAMPLE
    .\setup_scheduled_tasks.ps1
#>

param(
    [Parameter(Mandatory=$false)]
    [string]$BackendPath = "C:\NextGenProjects\ExcedeBackend",

    [Parameter(Mandatory=$false)]
    [string]$ApiBaseUrl = "http://localhost:8000",

    [Parameter(Mandatory=$false)]
    [string]$TaskPrefix = "ExcedeBackend",

    [Parameter(Mandatory=$false)]
    [string]$ScheduleTime = "06:00AM"
)

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "ExcedeBackend Scheduled Tasks Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verify paths exist
$scriptPath = Join-Path $BackendPath "scripts\scheduled_sales_report.ps1"
if (-not (Test-Path $scriptPath)) {
    Write-Error "Script not found: $scriptPath"
    exit 1
}

Write-Host "Configuration:" -ForegroundColor Yellow
Write-Host "  Backend Path: $BackendPath"
Write-Host "  Script Path:  $scriptPath"
Write-Host "  API URL:      $ApiBaseUrl"
Write-Host "  Schedule:     Daily at $ScheduleTime"
Write-Host ""

# Common task settings
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RunOnlyIfNetworkAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Hours 2)

$principal = New-ScheduledTaskPrincipal `
    -UserId "SYSTEM" `
    -LogonType ServiceAccount `
    -RunLevel Highest

# Task 1: Sales by Salesman (Daily)
Write-Host "Creating task: Sales by Salesman (Daily)..." -ForegroundColor Cyan

$action1 = New-ScheduledTaskAction `
    -Execute "pwsh.exe" `
    -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$scriptPath`" -ReportType salesman -ApiBaseUrl `"$ApiBaseUrl`" -AutoPromote `$true"

$trigger1 = New-ScheduledTaskTrigger -Daily -At $ScheduleTime

$taskName1 = "$TaskPrefix - Sales Report (Salesman)"

try {
    # Remove old task if exists
    Unregister-ScheduledTask -TaskName $taskName1 -Confirm:$false -ErrorAction SilentlyContinue

    Register-ScheduledTask `
        -TaskName $taskName1 `
        -Action $action1 `
        -Trigger $trigger1 `
        -Settings $settings `
        -Principal $principal `
        -Description "Generate daily sales by salesman report via ExcedeBackend API" `
        -ErrorAction Stop

    Write-Host "  ✓ Created: $taskName1" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Failed: $taskName1 - $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""

# Task 2: Sales by Customer (Daily)
Write-Host "Creating task: Sales by Customer (Daily)..." -ForegroundColor Cyan

$action2 = New-ScheduledTaskAction `
    -Execute "pwsh.exe" `
    -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$scriptPath`" -ReportType customer -ApiBaseUrl `"$ApiBaseUrl`" -AutoPromote `$true"

$trigger2 = New-ScheduledTaskTrigger -Daily -At ([datetime]::Parse($ScheduleTime).AddMinutes(30).ToString("hh:mmtt"))

$taskName2 = "$TaskPrefix - Sales Report (Customer)"

try {
    Unregister-ScheduledTask -TaskName $taskName2 -Confirm:$false -ErrorAction SilentlyContinue

    Register-ScheduledTask `
        -TaskName $taskName2 `
        -Action $action2 `
        -Trigger $trigger2 `
        -Settings $settings `
        -Principal $principal `
        -Description "Generate daily sales by customer report via ExcedeBackend API" `
        -ErrorAction Stop

    Write-Host "  ✓ Created: $taskName2" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Failed: $taskName2 - $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""

# Task 3: Weekly Report (Monday)
Write-Host "Creating task: Weekly Report (Monday)..." -ForegroundColor Cyan

$action3 = New-ScheduledTaskAction `
    -Execute "pwsh.exe" `
    -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$scriptPath`" -ReportType salesman -ApiBaseUrl `"$ApiBaseUrl`" -MonthsBack 1 -AutoPromote `$true"

$trigger3 = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday -At "07:00AM"

$taskName3 = "$TaskPrefix - Weekly Sales Report"

try {
    Unregister-ScheduledTask -TaskName $taskName3 -Confirm:$false -ErrorAction SilentlyContinue

    Register-ScheduledTask `
        -TaskName $taskName3 `
        -Action $action3 `
        -Trigger $trigger3 `
        -Settings $settings `
        -Principal $principal `
        -Description "Generate weekly sales summary report via ExcedeBackend API" `
        -ErrorAction Stop

    Write-Host "  ✓ Created: $taskName3" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Failed: $taskName3 - $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Verify tasks in Task Scheduler"
Write-Host "  2. Test run: Get-ScheduledTask | Where-Object {`$_.TaskName -like '$TaskPrefix*'}"
Write-Host "  3. Run manually: Start-ScheduledTask -TaskName '$taskName1'"
Write-Host "  4. Check logs: Get-Content logs\backend_stdout.log -Tail 50"
Write-Host ""

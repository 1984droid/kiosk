#Requires -Version 7.0
#Requires -RunAsAdministrator

<#
.SYNOPSIS
    Setup Windows Task Scheduler for daily sales report workflow

.DESCRIPTION
    Creates a scheduled task that runs Monday-Friday at 6:30 AM
    to generate sales reports and refresh OneDrive Excel files.

.PARAMETER TaskName
    Name of the scheduled task (default: ExcedeBackend_DailySalesReport)

.PARAMETER ScriptPath
    Path to the workflow script (default: auto-detect from current location)

.PARAMETER ConfigPath
    Path to the configuration file (default: config/daily_sales_report.json)

.PARAMETER RunTime
    Time to run the task (default: 6:30 AM)

.PARAMETER UserAccount
    User account to run the task under (default: current user)

.EXAMPLE
    .\setup_daily_task.ps1

.EXAMPLE
    .\setup_daily_task.ps1 -RunTime "07:00" -UserAccount "DOMAIN\username"
#>

param(
    [Parameter(Mandatory=$false)]
    [string]$TaskName = "ExcedeBackend_DailySalesReport",

    [Parameter(Mandatory=$false)]
    [string]$ScriptPath,

    [Parameter(Mandatory=$false)]
    [string]$ConfigPath = "config/daily_sales_report.json",

    [Parameter(Mandatory=$false)]
    [string]$RunTime = "06:30",

    [Parameter(Mandatory=$false)]
    [string]$UserAccount = $env:USERNAME
)

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Daily Sales Report Task" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Auto-detect script path if not provided
if (-not $ScriptPath) {
    $ScriptPath = Join-Path $PSScriptRoot "daily_sales_report_workflow.ps1"
}

# Validate script exists
if (-not (Test-Path $ScriptPath)) {
    Write-Host "[ERROR] Workflow script not found: $ScriptPath" -ForegroundColor Red
    exit 1
}

$ScriptPath = (Resolve-Path $ScriptPath).Path

# Resolve config path
if (-not [System.IO.Path]::IsPathRooted($ConfigPath)) {
    $ConfigPath = Join-Path $PSScriptRoot ".." $ConfigPath
}

Write-Host "Configuration:" -ForegroundColor Yellow
Write-Host "  Task Name:     $TaskName"
Write-Host "  Script:        $ScriptPath"
Write-Host "  Config:        $ConfigPath"
Write-Host "  Run Time:      $RunTime (Monday-Friday)"
Write-Host "  User Account:  $UserAccount"
Write-Host ""

# Check if task already exists
$existingTask = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue

if ($existingTask) {
    Write-Host "[WARN] Task '$TaskName' already exists" -ForegroundColor Yellow
    $response = Read-Host "Do you want to replace it? (y/n)"

    if ($response -ne "y" -and $response -ne "Y") {
        Write-Host "Setup cancelled" -ForegroundColor Yellow
        exit 0
    }

    Write-Host "Removing existing task..." -ForegroundColor Yellow
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    Write-Host "[OK] Existing task removed" -ForegroundColor Green
    Write-Host ""
}

# Create scheduled task action
$pwshPath = (Get-Command pwsh).Source
$actionArgs = "-NoProfile -ExecutionPolicy Bypass -File `"$ScriptPath`" -ConfigPath `"$ConfigPath`""

Write-Host "Creating scheduled task..." -ForegroundColor Cyan
Write-Host "  Executable: $pwshPath"
Write-Host "  Arguments:  $actionArgs"
Write-Host ""

$action = New-ScheduledTaskAction `
    -Execute $pwshPath `
    -Argument $actionArgs `
    -WorkingDirectory (Split-Path $ScriptPath -Parent)

# Create trigger for Monday-Friday at specified time
$trigger = New-ScheduledTaskTrigger `
    -Weekly `
    -DaysOfWeek Monday, Tuesday, Wednesday, Thursday, Friday `
    -At $RunTime

# Create task settings
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RunOnlyIfNetworkAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Hours 2)

# Create principal (user context)
$principal = New-ScheduledTaskPrincipal `
    -UserId $UserAccount `
    -LogonType Interactive `
    -RunLevel Highest

# Register the task
try {
    $task = Register-ScheduledTask `
        -TaskName $TaskName `
        -Action $action `
        -Trigger $trigger `
        -Settings $settings `
        -Principal $principal `
        -Description "Daily sales report generation and OneDrive Excel refresh (Monday-Friday at $RunTime)" `
        -ErrorAction Stop

    Write-Host "========================================" -ForegroundColor Green
    Write-Host "[OK] Task Created Successfully" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Task Details:" -ForegroundColor Yellow
    Write-Host "  Name:          $($task.TaskName)"
    Write-Host "  Path:          $($task.TaskPath)"
    Write-Host "  State:         $($task.State)"
    Write-Host "  Next Run:      $(Get-ScheduledTask -TaskName $TaskName | Get-ScheduledTaskInfo | Select-Object -ExpandProperty NextRunTime)"
    Write-Host ""
    Write-Host "To test the task immediately, run:" -ForegroundColor Cyan
    Write-Host "  Start-ScheduledTask -TaskName '$TaskName'" -ForegroundColor White
    Write-Host ""
    Write-Host "To view task history:" -ForegroundColor Cyan
    Write-Host "  Get-ScheduledTask -TaskName '$TaskName' | Get-ScheduledTaskInfo" -ForegroundColor White
    Write-Host ""
    Write-Host "To remove the task:" -ForegroundColor Cyan
    Write-Host "  Unregister-ScheduledTask -TaskName '$TaskName' -Confirm:`$false" -ForegroundColor White
    Write-Host ""

} catch {
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "[ERROR] Failed to Create Task" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "Common issues:" -ForegroundColor Yellow
    Write-Host "  1. Script must be run as Administrator"
    Write-Host "  2. User account must have permission to create scheduled tasks"
    Write-Host "  3. PowerShell execution policy may need adjustment"
    Write-Host ""
    exit 1
}

# Offer to test the task now
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Test Task Now?" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
$response = Read-Host "Do you want to run the task now to test it? (y/n)"

if ($response -eq "y" -or $response -eq "Y") {
    Write-Host ""
    Write-Host "Starting task..." -ForegroundColor Cyan
    Start-ScheduledTask -TaskName $TaskName

    Write-Host "Task started. Monitor the output in:" -ForegroundColor Yellow

    # Try to determine log location from config
    try {
        $config = Get-Content $ConfigPath -Raw | ConvertFrom-Json
        $logFolder = $config.local_temp_folder
        Write-Host "  Log Folder: $logFolder" -ForegroundColor White
    } catch {
        Write-Host "  (Check config for log folder location)" -ForegroundColor White
    }

    Write-Host ""
    Write-Host "You can also check Task Scheduler's Last Run Result:" -ForegroundColor Yellow
    Write-Host "  Get-ScheduledTask -TaskName '$TaskName' | Get-ScheduledTaskInfo" -ForegroundColor White
    Write-Host ""
}

Write-Host "Setup complete!" -ForegroundColor Green
exit 0

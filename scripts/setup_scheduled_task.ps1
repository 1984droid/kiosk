# PowerShell script to setup Windows Task Scheduler for daily WIP emails
# Run this as Administrator from the ExcedeBackend directory

param(
    [string]$Time = "08:00",  # Default time to run (8:00 AM)
    [string]$PythonPath = "python",  # Path to Python executable
    [string]$TaskName = "WIP Daily Email Report - ExcedeBackend"
)

$ScriptPath = Join-Path $PSScriptRoot "send_wip_emails.py"
$WorkingDir = Split-Path $PSScriptRoot

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "WIP Email Scheduler Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Task name: $TaskName" -ForegroundColor White
Write-Host "Script: $ScriptPath" -ForegroundColor White
Write-Host "Working directory: $WorkingDir" -ForegroundColor White
Write-Host "Schedule: Weekdays at $Time" -ForegroundColor White
Write-Host ""

# Check if script exists
if (-not (Test-Path $ScriptPath)) {
    Write-Host "ERROR: Script not found at $ScriptPath" -ForegroundColor Red
    exit 1
}

# Check if .env exists
$EnvFile = Join-Path $WorkingDir ".env"
if (-not (Test-Path $EnvFile)) {
    Write-Host "WARNING: .env file not found at $EnvFile" -ForegroundColor Yellow
    Write-Host "Make sure to configure SMTP settings before the task runs" -ForegroundColor Yellow
    Write-Host ""
}

# Create the action (what to run)
$ActionArgs = "$ScriptPath --all"
$Action = New-ScheduledTaskAction `
    -Execute $PythonPath `
    -Argument $ActionArgs `
    -WorkingDirectory $WorkingDir

# Create the trigger (when to run) - weekdays at specified time
$Trigger = New-ScheduledTaskTrigger `
    -Weekly `
    -DaysOfWeek Monday, Tuesday, Wednesday, Thursday, Friday `
    -At $Time

# Create settings
$Settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RunOnlyIfNetworkAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 30)

# Create principal (run as current user)
$Principal = New-ScheduledTaskPrincipal `
    -UserId $env:USERNAME `
    -LogonType S4U `
    -RunLevel Limited

# Register the task
try {
    # Remove existing task if it exists
    $ExistingTask = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
    if ($ExistingTask) {
        Write-Host "Removing existing task..." -ForegroundColor Yellow
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    }

    # Register new task
    Register-ScheduledTask `
        -TaskName $TaskName `
        -Action $Action `
        -Trigger $Trigger `
        -Settings $Settings `
        -Principal $Principal `
        -Description "Automatically generate and email WIP reports every weekday using ExcedeBackend" `
        -ErrorAction Stop

    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "SUCCESS: Task scheduled successfully!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "The task will run:" -ForegroundColor Cyan
    Write-Host "  • Every weekday at $Time" -ForegroundColor White
    Write-Host "  • Command: $PythonPath $ActionArgs" -ForegroundColor White
    Write-Host "  • Working directory: $WorkingDir" -ForegroundColor White
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "  1. Configure .env with SMTP settings" -ForegroundColor White
    Write-Host "  2. Create branch_emails.json in project root" -ForegroundColor White
    Write-Host "  3. Test the task manually (see below)" -ForegroundColor White
    Write-Host ""
    Write-Host "To test the task manually:" -ForegroundColor Cyan
    Write-Host "  Start-ScheduledTask -TaskName '$TaskName'" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "To view/modify the task:" -ForegroundColor Cyan
    Write-Host "  taskschd.msc" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "To check task status:" -ForegroundColor Cyan
    Write-Host "  Get-ScheduledTask -TaskName '$TaskName' | Get-ScheduledTaskInfo" -ForegroundColor Yellow
    Write-Host ""

} catch {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "ERROR: Failed to create scheduled task" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "Possible solutions:" -ForegroundColor Yellow
    Write-Host "  • Run PowerShell as Administrator" -ForegroundColor White
    Write-Host "  • Check that Python is in your PATH" -ForegroundColor White
    Write-Host "  • Verify script path is correct" -ForegroundColor White
    Write-Host ""
    exit 1
}

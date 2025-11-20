# PowerShell script to setup multiple WIP email schedules
# Run this as Administrator

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "WIP Multiple Schedule Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$ScriptPath = Join-Path $PSScriptRoot "send_wip_emails_scheduled.py"
$WorkingDir = Split-Path $PSScriptRoot
$PythonPath = "python"

# Check if script exists
if (-not (Test-Path $ScriptPath)) {
    Write-Host "ERROR: Script not found at $ScriptPath" -ForegroundColor Red
    exit 1
}

# Check if mapping file exists
$MappingFile = Join-Path $WorkingDir "branch_emails_scheduled.json"
if (-not (Test-Path $MappingFile)) {
    Write-Host "WARNING: $MappingFile not found" -ForegroundColor Yellow
    Write-Host "Copy branch_emails_scheduled.json.example to branch_emails_scheduled.json" -ForegroundColor Yellow
    Write-Host ""

    $Response = Read-Host "Continue anyway? (y/n)"
    if ($Response -ne "y") {
        exit 1
    }
}

# Define schedule groups
$Schedules = @(
    @{
        Name = "WIP Morning - Managers"
        Group = "morning"
        Time = "08:00"
        Description = "Send WIP to branch managers at 8 AM"
    },
    @{
        Name = "WIP Midday - Supervisors"
        Group = "midday"
        Time = "12:00"
        Description = "Send WIP to supervisors at noon"
    },
    @{
        Name = "WIP Afternoon - Corporate"
        Group = "afternoon"
        Time = "15:00"
        Description = "Send WIP to corporate office at 3 PM"
    }
)

Write-Host "Creating scheduled tasks for:" -ForegroundColor White
foreach ($Schedule in $Schedules) {
    Write-Host "  • $($Schedule.Name) at $($Schedule.Time)" -ForegroundColor Gray
}
Write-Host ""

# Create tasks
$SuccessCount = 0
$FailCount = 0

foreach ($Schedule in $Schedules) {
    Write-Host "Creating: $($Schedule.Name)..." -ForegroundColor Cyan

    try {
        # Remove existing task if it exists
        $ExistingTask = Get-ScheduledTask -TaskName $Schedule.Name -ErrorAction SilentlyContinue
        if ($ExistingTask) {
            Write-Host "  Removing existing task..." -ForegroundColor Yellow
            Unregister-ScheduledTask -TaskName $Schedule.Name -Confirm:$false
        }

        # Create action
        $ActionArgs = "$ScriptPath --group $($Schedule.Group)"
        $Action = New-ScheduledTaskAction `
            -Execute $PythonPath `
            -Argument $ActionArgs `
            -WorkingDirectory $WorkingDir

        # Create trigger (weekdays)
        $Trigger = New-ScheduledTaskTrigger `
            -Weekly `
            -DaysOfWeek Monday, Tuesday, Wednesday, Thursday, Friday `
            -At $Schedule.Time

        # Create settings
        $Settings = New-ScheduledTaskSettingsSet `
            -AllowStartIfOnBatteries `
            -DontStopIfGoingOnBatteries `
            -StartWhenAvailable `
            -RunOnlyIfNetworkAvailable `
            -ExecutionTimeLimit (New-TimeSpan -Minutes 30)

        # Create principal
        $Principal = New-ScheduledTaskPrincipal `
            -UserId $env:USERNAME `
            -LogonType S4U `
            -RunLevel Limited

        # Register task
        Register-ScheduledTask `
            -TaskName $Schedule.Name `
            -Action $Action `
            -Trigger $Trigger `
            -Settings $Settings `
            -Principal $Principal `
            -Description $Schedule.Description `
            -ErrorAction Stop | Out-Null

        Write-Host "  [OK] Created successfully" -ForegroundColor Green
        $SuccessCount++

    } catch {
        Write-Host "  [FAIL] $($_.Exception.Message)" -ForegroundColor Red
        $FailCount++
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor White
Write-Host "Summary:" -ForegroundColor White
Write-Host "  Created: $SuccessCount" -ForegroundColor $(if ($SuccessCount -gt 0) { "Green" } else { "Gray" })
Write-Host "  Failed: $FailCount" -ForegroundColor $(if ($FailCount -gt 0) { "Red" } else { "Gray" })
Write-Host "========================================" -ForegroundColor White
Write-Host ""

if ($SuccessCount -eq $Schedules.Count) {
    Write-Host "[OK] All tasks created successfully!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "  1. Configure branch_emails_scheduled.json" -ForegroundColor White
    Write-Host "  2. Test manually:" -ForegroundColor White
    Write-Host "     Start-ScheduledTask -TaskName 'WIP Morning - Managers'" -ForegroundColor Yellow
    Write-Host "  3. View in Task Scheduler: taskschd.msc" -ForegroundColor White
    Write-Host ""
    Write-Host "Tasks will run:" -ForegroundColor Cyan
    Write-Host "  • Morning: Weekdays at 8:00 AM" -ForegroundColor White
    Write-Host "  • Midday: Weekdays at 12:00 PM" -ForegroundColor White
    Write-Host "  • Afternoon: Weekdays at 3:00 PM" -ForegroundColor White
    Write-Host ""
} else {
    Write-Host "[WARN] Some tasks failed to create" -ForegroundColor Yellow
    Write-Host "You may need to run this script as Administrator" -ForegroundColor Yellow
    Write-Host ""
}

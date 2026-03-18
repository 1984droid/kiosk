# PowerShell script to setup weekly and daily WIP schedules
# Run this as Administrator
# Supports both daily (weekdays) and weekly (specific day) schedules

param(
    [string]$MappingFile = "branch_emails_scheduled.json",
    [string]$PythonPath = "python"
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "WIP Schedule Setup (Daily + Weekly)" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$ScriptPath = Join-Path $PSScriptRoot "send_wip_emails_scheduled.py"
$WorkingDir = Split-Path $PSScriptRoot
$FullMappingPath = Join-Path $WorkingDir $MappingFile

# Check if script exists
if (-not (Test-Path $ScriptPath)) {
    Write-Host "ERROR: Script not found at $ScriptPath" -ForegroundColor Red
    exit 1
}

# Check if mapping file exists
if (-not (Test-Path $FullMappingPath)) {
    Write-Host "ERROR: Mapping file not found: $FullMappingPath" -ForegroundColor Red
    Write-Host "Copy branch_emails_scheduled.json.example or branch_emails_scheduled.json" -ForegroundColor Yellow
    exit 1
}

# Load and parse mapping file
Write-Host "Loading configuration from: $MappingFile" -ForegroundColor White
try {
    $Config = Get-Content $FullMappingPath -Raw | ConvertFrom-Json
    $Groups = $Config.groups
} catch {
    Write-Host "ERROR: Failed to parse mapping file: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

Write-Host "Found $($Groups.PSObject.Properties.Count) group(s)" -ForegroundColor White
Write-Host ""

# Process each group
$SuccessCount = 0
$FailCount = 0

foreach ($GroupProperty in $Groups.PSObject.Properties) {
    $GroupName = $GroupProperty.Name
    $GroupConfig = $GroupProperty.Value

    $Schedule = $GroupConfig.schedule
    if (-not $Schedule) { $Schedule = "daily" }  # Default to daily if not specified

    $Time = $GroupConfig.time
    $Description = $GroupConfig.description
    $Day = $GroupConfig.day  # For weekly schedules - can be string or array

    # Build task name
    $TaskName = "WIP - $($Description -replace '[^\w\s-]', '')"
    if (-not $TaskName) {
        $TaskName = "WIP - $GroupName"
    }

    Write-Host "Creating: $TaskName" -ForegroundColor Cyan
    Write-Host "  Group: $GroupName" -ForegroundColor Gray
    Write-Host "  Schedule: $Schedule" -ForegroundColor Gray
    Write-Host "  Time: $Time" -ForegroundColor Gray
    if ($Day) {
        if ($Day -is [array]) {
            Write-Host "  Days: $($Day -join ', ')" -ForegroundColor Gray
        } else {
            Write-Host "  Day: $Day" -ForegroundColor Gray
        }
    }

    try {
        # Remove existing task if it exists
        $ExistingTask = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
        if ($ExistingTask) {
            Write-Host "  Removing existing task..." -ForegroundColor Yellow
            Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
        }

        # Create action
        $ActionArgs = "$ScriptPath --group $GroupName --mapping $MappingFile"
        $Action = New-ScheduledTaskAction `
            -Execute $PythonPath `
            -Argument $ActionArgs `
            -WorkingDirectory $WorkingDir

        # Create trigger based on schedule type
        if ($Schedule -eq "weekly") {
            # Weekly schedule on specific day(s)
            if (-not $Day) {
                Write-Host "  [WARN] Weekly schedule but no day specified, using Monday" -ForegroundColor Yellow
                $Day = "Monday"
            }

            # Handle both single day (string) and multiple days (array)
            if ($Day -is [array]) {
                $DaysOfWeek = $Day
            } else {
                $DaysOfWeek = @($Day)
            }

            $Trigger = New-ScheduledTaskTrigger `
                -Weekly `
                -DaysOfWeek $DaysOfWeek `
                -At $Time

        } else {
            # Daily schedule (weekdays)
            $Trigger = New-ScheduledTaskTrigger `
                -Weekly `
                -DaysOfWeek Monday, Tuesday, Wednesday, Thursday, Friday `
                -At $Time
        }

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

        # Build full description
        $FullDescription = $Description
        if ($Schedule -eq "weekly") {
            if ($Day -is [array]) {
                $DayString = $Day -join ", "
                $FullDescription += " (Every $DayString at $Time)"
            } else {
                $FullDescription += " (Every $Day at $Time)"
            }
        } else {
            $FullDescription += " (Weekdays at $Time)"
        }

        # Register task
        Register-ScheduledTask `
            -TaskName $TaskName `
            -Action $Action `
            -Trigger $Trigger `
            -Settings $Settings `
            -Principal $Principal `
            -Description $FullDescription `
            -ErrorAction Stop | Out-Null

        Write-Host "  [OK] Created successfully" -ForegroundColor Green
        $SuccessCount++

    } catch {
        Write-Host "  [FAIL] $($_.Exception.Message)" -ForegroundColor Red
        $FailCount++
    }

    Write-Host ""
}

Write-Host "========================================" -ForegroundColor White
Write-Host "Summary:" -ForegroundColor White
Write-Host "  Created: $SuccessCount" -ForegroundColor $(if ($SuccessCount -gt 0) { "Green" } else { "Gray" })
Write-Host "  Failed: $FailCount" -ForegroundColor $(if ($FailCount -gt 0) { "Red" } else { "Gray" })
Write-Host "========================================" -ForegroundColor White
Write-Host ""

if ($SuccessCount -gt 0) {
    Write-Host "[OK] Tasks created successfully!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "  1. Test a task manually:" -ForegroundColor White
    Write-Host "     Get-ScheduledTask | Where-Object { `$_.TaskName -like 'WIP*' }" -ForegroundColor Yellow
    Write-Host "     Start-ScheduledTask -TaskName '<task name>'" -ForegroundColor Yellow
    Write-Host "  2. View in Task Scheduler: taskschd.msc" -ForegroundColor White
    Write-Host ""
    Write-Host "View all WIP tasks:" -ForegroundColor Cyan
    Get-ScheduledTask | Where-Object { $_.TaskName -like "WIP*" } | Format-Table TaskName, State, @{Label="Next Run"; Expression={(Get-ScheduledTaskInfo $_).NextRunTime}} -AutoSize
    Write-Host ""
}

if ($FailCount -gt 0) {
    Write-Host "[WARN] Some tasks failed to create" -ForegroundColor Yellow
    Write-Host "You may need to run this script as Administrator" -ForegroundColor Yellow
    Write-Host ""
}

#Requires -Version 5.1
<#
.SYNOPSIS
    Fix the scheduled task to run on weekdays only
#>

$ErrorActionPreference = "Stop"

$TaskName = "ExcedeMonthlyChargeSalesReport"
$TaskPath = "\Excede\"

Write-Host "Updating task schedule to weekdays only..." -ForegroundColor Cyan

# Create new trigger with weekdays only
$newTrigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday -At "06:30AM"

# Update the task with new trigger
Set-ScheduledTask -TaskName $TaskName -TaskPath $TaskPath -Trigger $newTrigger | Out-Null

Write-Host "Task schedule updated successfully!" -ForegroundColor Green
Write-Host "The task will now run Monday-Friday at 6:30 AM" -ForegroundColor Yellow

# Show the task details
$task = Get-ScheduledTask -TaskName $TaskName -TaskPath $TaskPath
Write-Host ""
Write-Host "Task Status: $($task.State)" -ForegroundColor Yellow

# Log Monitor for ExcedeBackend
# Opens a persistent window that shows real-time logs

$logFile = "C:\NextGenProjects\ExcedeBackend\logs\scheduler.log"
$ErrorActionPreference = "Continue"

# Create logs directory if it doesn't exist
$logDir = Split-Path $logFile -Parent
if (-not (Test-Path $logDir)) {
    New-Item -ItemType Directory -Path $logDir -Force | Out-Null
}

# Touch the log file if it doesn't exist
if (-not (Test-Path $logFile)) {
    New-Item -ItemType File -Path $logFile -Force | Out-Null
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ExcedeBackend Log Monitor" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Monitoring: $logFile" -ForegroundColor Yellow
Write-Host "Press Ctrl+C to exit" -ForegroundColor Gray
Write-Host ""
Write-Host "----------------------------------------" -ForegroundColor DarkGray
Write-Host ""

# Show last 20 lines first
if ((Get-Item $logFile).Length -gt 0) {
    Write-Host "[RECENT LOG ENTRIES]" -ForegroundColor DarkGray
    Get-Content $logFile -Tail 20 | ForEach-Object {
        if ($_ -match "ERROR") {
            Write-Host $_ -ForegroundColor Red
        } elseif ($_ -match "WARNING") {
            Write-Host $_ -ForegroundColor Yellow
        } elseif ($_ -match "SUCCESS|OK") {
            Write-Host $_ -ForegroundColor Green
        } else {
            Write-Host $_ -ForegroundColor White
        }
    }
    Write-Host ""
    Write-Host "----------------------------------------" -ForegroundColor DarkGray
    Write-Host "[LIVE UPDATES]" -ForegroundColor DarkGray
    Write-Host ""
}

# Tail the log file in real-time
Get-Content $logFile -Wait -Tail 0 | ForEach-Object {
    $line = $_
    if ($line -match "ERROR") {
        Write-Host $line -ForegroundColor Red
    } elseif ($line -match "WARNING") {
        Write-Host $line -ForegroundColor Yellow
    } elseif ($line -match "SUCCESS|completed successfully|OK") {
        Write-Host $line -ForegroundColor Green
    } elseif ($line -match "INFO|Starting") {
        Write-Host $line -ForegroundColor Cyan
    } else {
        Write-Host $line -ForegroundColor White
    }
}

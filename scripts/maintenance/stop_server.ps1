#Requires -Version 5.0
<#
.SYNOPSIS
    Stop any process using port 8000

.DESCRIPTION
    Finds and terminates processes using port 8000 (ExcedeBackend default port)

.EXAMPLE
    .\scripts\stop_server.ps1
#>

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Stop ExcedeBackend Server" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$port = 8000

try {
    # Find process using port 8000
    Write-Host "Searching for processes using port $port..." -ForegroundColor Cyan

    $connections = netstat -ano | Select-String ":$port " | Select-String "LISTENING"

    if (-not $connections) {
        Write-Host "[OK] No process found using port $port" -ForegroundColor Green
        exit 0
    }

    # Extract PIDs
    $pids = @()
    foreach ($line in $connections) {
        if ($line -match '\s+(\d+)$') {
            $pid = $matches[1]
            if ($pid -notin $pids) {
                $pids += $pid
            }
        }
    }

    if ($pids.Count -eq 0) {
        Write-Host "[OK] No process found using port $port" -ForegroundColor Green
        exit 0
    }

    Write-Host "Found $($pids.Count) process(es) using port $port" -ForegroundColor Yellow
    Write-Host ""

    foreach ($pid in $pids) {
        try {
            $process = Get-Process -Id $pid -ErrorAction SilentlyContinue

            if ($process) {
                Write-Host "Killing process:" -ForegroundColor Yellow
                Write-Host "  PID:  $pid"
                Write-Host "  Name: $($process.ProcessName)"
                Write-Host "  Path: $($process.Path)"
                Write-Host ""

                Stop-Process -Id $pid -Force
                Write-Host "  [OK] Process $pid terminated" -ForegroundColor Green
            } else {
                Write-Host "  [WARN] Process $pid already terminated" -ForegroundColor Gray
            }
        } catch {
            $errMsg = $_.Exception.Message
            Write-Host "  X Failed to kill process ${pid}: $errMsg" -ForegroundColor Red
        }
        Write-Host ""
    }

    # Verify port is free
    Start-Sleep -Milliseconds 500
    $stillRunning = netstat -ano | Select-String ":$port " | Select-String "LISTENING"

    if ($stillRunning) {
        Write-Host "[WARN] Warning: Port $port may still be in use" -ForegroundColor Yellow
        Write-Host "Try running this script again or restart your computer" -ForegroundColor Yellow
        exit 1
    } else {
        Write-Host "========================================" -ForegroundColor Green
        Write-Host "[OK] Port $port is now free" -ForegroundColor Green
        Write-Host "========================================" -ForegroundColor Green
        exit 0
    }

} catch {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "Error" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
}

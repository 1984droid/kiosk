@echo off
echo ========================================
echo Restarting Data Refresher Service
echo ========================================

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script must be run as Administrator!
    echo.
    echo Right-click this file and select "Run as administrator"
    echo.
    pause
    exit /b 1
)

set SERVICE_NAME=KioskDataRefresher

echo.
echo Step 1: Stopping service...
echo ========================================
nssm stop %SERVICE_NAME%
timeout /t 2 /nobreak

echo.
echo Step 2: Starting service with updated branch list...
echo ========================================
echo Branches: 120, 130, 140, 170, 190, 199
nssm start %SERVICE_NAME%
timeout /t 3 /nobreak

echo.
echo Step 3: Checking status...
echo ========================================
nssm status %SERVICE_NAME%

echo.
echo ========================================
echo Data Refresher Service Restarted!
echo ========================================
echo.
echo The service will now cache data for branch 199!
echo.
echo Next refresh cycle: ~4 minutes
echo Branch 199 will be cached on next cycle
echo.
echo Monitor progress:
echo   C:\NextGenProjects\ExcedeBackend\logs\data_refresher_stdout.log
echo.
echo To verify branch 199 is caching, check logs for:
echo   [199] Fetching shop floor dashboard...
echo   [199] ✅ Cached shop floor dashboard
echo.
pause

@echo off
echo ========================================
echo Restarting ALL Excede Kiosk Services
echo ========================================

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script must be run as Administrator!
    pause
    exit /b 1
)

echo.
echo Step 1: Stopping all services...
echo ========================================
nssm stop ExcedeBackendAPI 2>nul
nssm stop KioskDataRefresher 2>nul
timeout /t 2 /nobreak

echo.
echo Step 2: Killing any orphaned processes...
echo ========================================
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING 2^>nul') do (
    echo Killing backend process %%a
    taskkill /F /PID %%a 2>nul
)
timeout /t 1 /nobreak

echo.
echo Step 3: Starting Data Refresher (caches data every 4 minutes)...
echo ========================================
nssm start KioskDataRefresher
timeout /t 2 /nobreak
nssm status KioskDataRefresher

echo.
echo Step 4: Starting Backend API (reads from Redis cache)...
echo ========================================
nssm start ExcedeBackendAPI
timeout /t 3 /nobreak
nssm status ExcedeBackendAPI

echo.
echo ========================================
echo All Services Restarted!
echo ========================================
echo.
echo Service Status:
nssm status KioskDataRefresher
nssm status ExcedeBackendAPI
echo.
echo IMPORTANT:
echo - Data Refresher is now caching data every 4 minutes (15-min TTL)
echo - Backend API reads from Redis cache (instant responses)
echo - First cache cycle takes ~8 minutes to populate all branches
echo.
echo Monitor Progress:
echo   Data Refresher: C:\NextGenProjects\ExcedeBackend\logs\data_refresher_stdout.log
echo   Backend API:    C:\NextGenProjects\ExcedeBackend\logs\backend_stdout.log
echo.
echo Valid Branches: 120, 130, 140, 170, 190
echo.
pause

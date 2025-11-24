@echo off
echo ========================================
echo Restarting Excede Kiosk Services
echo ========================================

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script must be run as Administrator!
    pause
    exit /b 1
)

echo.
echo Step 1: Restarting Data Refresher Service...
nssm stop KioskDataRefresher
timeout /t 3 /nobreak
nssm start KioskDataRefresher
echo Data Refresher restarted with 15-minute cache TTL

echo.
echo Step 2: Killing backend processes on port 8000...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING') do (
    echo Found process %%a on port 8000
    taskkill /F /PID %%a
)

echo.
echo ========================================
echo Services restarted!
echo ========================================
echo.
echo IMPORTANT: Wait 11-12 minutes for data refresher to complete one full cycle
echo before the kiosks will have fresh cached data.
echo.
echo You can monitor progress by checking:
echo   C:\NextGenProjects\ExcedeBackend\logs\data_refresher_stdout.log
echo.
pause

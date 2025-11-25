@echo off
echo ========================================
echo Starting Redis and Kiosk Services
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

echo.
echo Step 1: Starting Redis...
echo ========================================
sc query Redis | findstr "RUNNING" >nul
if %errorLevel% equ 0 (
    echo Redis is already running
) else (
    echo Starting Redis service...
    sc start Redis
    timeout /t 3 /nobreak
)

echo.
echo Step 2: Checking Redis status...
echo ========================================
sc query Redis | findstr STATE

echo.
echo Step 3: Restarting Data Refresher...
echo ========================================
nssm stop KioskDataRefresher 2>nul
timeout /t 2 /nobreak
echo Starting with branch list: 120, 130, 140, 170, 190, 199
nssm start KioskDataRefresher
timeout /t 3 /nobreak

echo.
echo Step 4: Restarting Backend API...
echo ========================================
nssm stop ExcedeBackendAPI 2>nul
timeout /t 2 /nobreak
nssm start ExcedeBackendAPI
timeout /t 3 /nobreak

echo.
echo ========================================
echo Services Status:
echo ========================================
echo.
echo Redis:
sc query Redis | findstr STATE
echo.
echo Data Refresher:
nssm status KioskDataRefresher
echo.
echo Backend API:
nssm status ExcedeBackendAPI

echo.
echo ========================================
echo All Services Started!
echo ========================================
echo.
echo Branch 199 should now work!
echo Wait ~4 minutes for the first cache cycle to complete.
echo.
echo Monitor progress:
echo   Data Refresher: C:\NextGenProjects\ExcedeBackend\logs\data_refresher_stderr.log
echo   Backend API:    C:\NextGenProjects\ExcedeBackend\logs\backend_stderr.log
echo.
echo To verify branch 199:
echo   http://localhost:8000/api/v1/kiosk/shop-floor?branch_id=199
echo.
pause

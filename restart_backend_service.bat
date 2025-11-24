@echo off
echo ========================================
echo Restarting Excede Backend API Service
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

set SERVICE_NAME=ExcedeBackendAPI

echo.
echo Step 1: Stopping service...
echo ========================================
nssm stop %SERVICE_NAME%
timeout /t 2 /nobreak

echo.
echo Step 2: Killing any orphaned processes on port 8000...
echo ========================================
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING 2^>nul') do (
    echo Killing process %%a
    taskkill /F /PID %%a 2>nul
)
timeout /t 1 /nobreak

echo.
echo Step 3: Starting service...
echo ========================================
nssm start %SERVICE_NAME%
timeout /t 3 /nobreak

echo.
echo Step 4: Checking status...
echo ========================================
nssm status %SERVICE_NAME%

echo.
echo ========================================
echo Backend API Service Restarted!
echo ========================================
echo.
echo Service is running on: http://localhost:8000
echo API docs: http://localhost:8000/docs
echo.
echo Logs location:
echo   stdout: C:\NextGenProjects\ExcedeBackend\logs\backend_stdout.log
echo   stderr: C:\NextGenProjects\ExcedeBackend\logs\backend_stderr.log
echo.
echo Test branch 199:
echo   http://localhost:8000/api/v1/kiosk/metrics/technicians?branch_id=199
echo.
pause

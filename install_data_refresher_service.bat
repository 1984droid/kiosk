@echo off
echo Installing Kiosk Data Refresher Service...
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script must be run as Administrator!
    echo Right-click and select "Run as Administrator"
    pause
    exit /b 1
)

REM Set paths
set SERVICE_NAME=KioskDataRefresher
set PYTHON_EXE=C:\NextGenProjects\ExcedeBackend\.venv\Scripts\python.exe
set SCRIPT_PATH=C:\NextGenProjects\ExcedeBackend\data_refresher_service.py
set WORK_DIR=C:\NextGenProjects\ExcedeBackend

echo Service Name: %SERVICE_NAME%
echo Python: %PYTHON_EXE%
echo Script: %SCRIPT_PATH%
echo Working Directory: %WORK_DIR%
echo.

REM Stop and remove existing service if it exists
echo Checking for existing service...
nssm status %SERVICE_NAME% >nul 2>&1
if %errorLevel% equ 0 (
    echo Stopping existing service...
    nssm stop %SERVICE_NAME%
    timeout /t 2 /nobreak >nul
    echo Removing existing service...
    nssm remove %SERVICE_NAME% confirm
)

REM Install the service
echo Installing new service...
nssm install %SERVICE_NAME% "%PYTHON_EXE%" "%SCRIPT_PATH%"

REM Configure service
echo Configuring service...
nssm set %SERVICE_NAME% AppDirectory "%WORK_DIR%"
nssm set %SERVICE_NAME% DisplayName "Kiosk Data Refresher"
nssm set %SERVICE_NAME% Description "Continuously refreshes kiosk data in Redis for instant dashboard responses"
nssm set %SERVICE_NAME% Start SERVICE_AUTO_START
nssm set %SERVICE_NAME% AppStdout "%WORK_DIR%\logs\data_refresher_stdout.log"
nssm set %SERVICE_NAME% AppStderr "%WORK_DIR%\logs\data_refresher_stderr.log"
nssm set %SERVICE_NAME% AppRotateFiles 1
nssm set %SERVICE_NAME% AppRotateBytes 1048576

REM Create logs directory
if not exist "%WORK_DIR%\logs" mkdir "%WORK_DIR%\logs"

REM Start the service
echo Starting service...
nssm start %SERVICE_NAME%

REM Check status
timeout /t 2 /nobreak >nul
nssm status %SERVICE_NAME%

echo.
echo ========================================
echo Service installed successfully!
echo ========================================
echo.
echo Useful commands:
echo   nssm start %SERVICE_NAME%
echo   nssm stop %SERVICE_NAME%
echo   nssm restart %SERVICE_NAME%
echo   nssm status %SERVICE_NAME%
echo   nssm edit %SERVICE_NAME%  (GUI editor)
echo.
echo Logs location:
echo   %WORK_DIR%\logs\
echo.
pause

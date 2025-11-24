@echo off
echo Installing Excede Backend API Service...

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script must be run as Administrator!
    pause
    exit /b 1
)

REM Set paths
set SERVICE_NAME=ExcedeBackendAPI
set PYTHON_EXE=C:\NextGenProjects\ExcedeBackend\.venv\Scripts\python.exe
set WORK_DIR=C:\NextGenProjects\ExcedeBackend

REM Stop and remove existing service if it exists
nssm stop %SERVICE_NAME% 2>nul
nssm remove %SERVICE_NAME% confirm 2>nul

REM Kill any process on port 8000
echo Killing any process on port 8000...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING') do (
    echo Found process %%a on port 8000
    taskkill /F /PID %%a
)

timeout /t 2 /nobreak

REM Install the service
echo Installing service...
nssm install %SERVICE_NAME% "%PYTHON_EXE%" -m uvicorn app.main:app --host 0.0.0.0 --port 8000

REM Configure service
nssm set %SERVICE_NAME% AppDirectory "%WORK_DIR%"
nssm set %SERVICE_NAME% DisplayName "Excede Backend API"
nssm set %SERVICE_NAME% Description "FastAPI backend for Excede kiosk dashboards with Redis caching"
nssm set %SERVICE_NAME% Start SERVICE_AUTO_START
nssm set %SERVICE_NAME% AppStdout "%WORK_DIR%\logs\backend_stdout.log"
nssm set %SERVICE_NAME% AppStderr "%WORK_DIR%\logs\backend_stderr.log"
nssm set %SERVICE_NAME% AppRotateFiles 1
nssm set %SERVICE_NAME% AppRotateBytes 10485760

REM Set service dependencies - start after Redis
nssm set %SERVICE_NAME% DependOnService Redis

REM Start the service
echo Starting service...
nssm start %SERVICE_NAME%

REM Check status
timeout /t 3 /nobreak
nssm status %SERVICE_NAME%

echo.
echo ========================================
echo Backend API Service Installed!
echo ========================================
echo.
echo Service Name: %SERVICE_NAME%
echo Display Name: Excede Backend API
echo Port: 8000
echo Logs: %WORK_DIR%\logs\
echo.
echo Commands:
echo   Start:   nssm start %SERVICE_NAME%
echo   Stop:    nssm stop %SERVICE_NAME%
echo   Restart: nssm restart %SERVICE_NAME%
echo   Status:  nssm status %SERVICE_NAME%
echo.
pause

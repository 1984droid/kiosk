@echo off
echo ========================================
echo Fixing Backend Service
echo ========================================

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script must be run as Administrator!
    pause
    exit /b 1
)

echo.
echo Step 1: Stop NSSM service...
nssm stop ExcedeBackendAPI
timeout /t 3 /nobreak

echo.
echo Step 2: Kill ALL processes on port 8000...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING') do (
    echo Killing process %%a on port 8000
    taskkill /F /PID %%a
)
timeout /t 2 /nobreak

echo.
echo Step 3: Verify port 8000 is clear...
netstat -ano | findstr :8000 | findstr LISTENING
if %errorLevel% equ 0 (
    echo ERROR: Port 8000 is still in use!
    pause
    exit /b 1
) else (
    echo Port 8000 is clear!
)

echo.
echo Step 4: Start backend service...
nssm start ExcedeBackendAPI
timeout /t 5 /nobreak

echo.
echo Step 5: Check service status...
nssm status ExcedeBackendAPI

echo.
echo Step 6: Verify port 8000 is now listening...
netstat -ano | findstr :8000 | findstr LISTENING

echo.
echo ========================================
echo Backend Service Fixed!
echo ========================================
echo.
pause

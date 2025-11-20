@echo off
echo ============================================================
echo Restarting Server for Network Access
echo ============================================================
echo.
echo Step 1: Stopping any existing Python servers on port 8000...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":8000"') do (
    taskkill /F /PID %%a 2>nul
)
timeout /t 2 >nul

echo.
echo Step 2: Starting production server on 0.0.0.0:8000...
echo.
echo Your server will be accessible at:
echo   Local: http://localhost:8000
echo   Network: http://192.168.12.196:8000
echo.
echo Press Ctrl+C to stop the server
echo.
python run_server.py

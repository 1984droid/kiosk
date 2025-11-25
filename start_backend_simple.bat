@echo off
echo ========================================
echo Starting Excede Backend API (Simple)
echo ========================================
echo.

REM Kill any existing process on port 8000
echo Checking for existing processes on port 8000...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING 2^>nul') do (
    echo Found process %%a, killing it...
    taskkill /F /PID %%a 2>nul
)
timeout /t 2 /nobreak

echo.
echo Starting backend API server...
echo ========================================

REM Change to backend directory
cd /d C:\NextGenProjects\ExcedeBackend

REM Activate virtual environment and run
call .venv\Scripts\activate.bat

echo.
echo Starting uvicorn on http://localhost:8000
echo Press Ctrl+C to stop the server
echo.

REM Run the backend server
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

pause

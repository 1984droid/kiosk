@echo off
REM Send WIP Teegardin Early Bird Report
REM This script sends WIP reports to the daily_teegardin group

cd /d "%~dp0..\.."

REM Run the script using virtual environment Python
.venv\Scripts\python.exe scripts\workflows\send_wip_emails_scheduled.py --group daily_teegardin

REM Check exit code
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Script failed with exit code %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)

echo SUCCESS: WIP Teegardin report sent

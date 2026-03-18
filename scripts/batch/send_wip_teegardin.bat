@echo off
REM Send WIP Teegardin Early Bird Report
REM This script sends WIP reports to the daily_teegardin group

cd /d "%~dp0..\.."

REM Run the script using Python 3.14
C:\Python314\python.exe scripts\send_wip_emails_scheduled.py --group daily_teegardin

REM Check exit code
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Script failed with exit code %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)

echo SUCCESS: WIP Teegardin report sent

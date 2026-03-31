@echo off
REM Send WIP Morning Mass Report
REM This script sends WIP reports to the daily_massmorning group

cd /d "%~dp0..\.."

REM Run the script using Python 3.14
C:\Python314\python.exe scripts\send_wip_emails_scheduled.py --group daily_massmorning

REM Check exit code
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Script failed with exit code %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)

echo SUCCESS: WIP morning mass report sent

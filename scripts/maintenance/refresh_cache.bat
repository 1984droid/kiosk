@echo off
REM Refresh Cache Script - Windows Batch Wrapper
REM Manually refresh all Redis cache entries for dashboards

cd /d "%~dp0\.."

echo ================================================================================
echo                        CACHE REFRESH SCRIPT
echo ================================================================================
echo.

REM Check if virtual environment exists
if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Virtual environment not found at .venv\
    echo Please run setup first
    exit /b 1
)

echo Running cache refresh...
echo.

REM Run the Python script with all arguments passed through
.venv\Scripts\python.exe scripts\refresh_cache.py %*

REM Check exit code
if %ERRORLEVEL% EQU 0 (
    echo.
    echo Cache refresh completed successfully!
) else if %ERRORLEVEL% EQU 130 (
    echo.
    echo Cache refresh interrupted by user
) else (
    echo.
    echo Cache refresh failed with errors
    exit /b %ERRORLEVEL%
)

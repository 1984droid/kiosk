@echo off
echo Checking if Redis is running...
echo.

REM Try to start Redis if not running
sc query Redis >nul 2>&1
if %errorlevel% equ 0 (
    echo Redis service found!
    sc query Redis
) else (
    echo Redis service not found. Trying to start redis-server.exe...
    start "Redis Server" "C:\Program Files\Redis\redis-server.exe"
    timeout /t 2 >nul
)

echo.
echo Testing Redis connection...
python test_redis.py

pause

@echo off
echo ========================================
echo Excede Kiosk Services Status
echo ========================================
echo.

echo Data Refresher Service:
nssm status KioskDataRefresher 2>nul || echo   [NOT INSTALLED]
echo.

echo Backend API Service:
nssm status ExcedeBackendAPI 2>nul || echo   [NOT INSTALLED]
echo.

echo ========================================
echo Port Status
echo ========================================
echo.

echo Redis (port 6969):
netstat -ano | findstr :6969 | findstr LISTENING || echo   [NOT LISTENING]
echo.

echo Backend API (port 8000):
netstat -ano | findstr :8000 | findstr LISTENING || echo   [NOT LISTENING]
echo.

echo ========================================
echo Redis Cache Status
echo ========================================
redis-cli -p 6969 KEYS "kiosk:shop_floor:*" 2>nul || echo   [CANNOT CONNECT TO REDIS]
echo.

echo ========================================
echo Recent Logs
echo ========================================
echo.
echo Data Refresher (last 5 lines):
tail -5 C:\NextGenProjects\ExcedeBackend\logs\data_refresher_stdout.log 2>nul || echo   [NO LOGS]
echo.
echo Backend API (last 5 lines):
tail -5 C:\NextGenProjects\ExcedeBackend\logs\backend_stdout.log 2>nul || echo   [NO LOGS]
echo.

pause

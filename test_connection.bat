@echo off
echo Testing Excede Kiosk Network Connectivity...
echo.
echo ========================================
echo Your IP Address:
ipconfig | findstr "IPv4"
echo.
echo ========================================
echo Backend API Status (Port 8000):
netstat -ano | findstr ":8000" | findstr "LISTENING"
if %errorlevel% equ 0 (
    echo [OK] Backend is running and listening
) else (
    echo [ERROR] Backend is not running!
    echo Run: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
)
echo.
echo ========================================
echo Frontend Kiosk Status (Port 5173):
netstat -ano | findstr ":5173" | findstr "LISTENING"
if %errorlevel% equ 0 (
    echo [OK] Frontend is running and listening
) else (
    echo [ERROR] Frontend is not running!
    echo Run: npm run dev
)
echo.
echo ========================================
echo Testing Backend API (local):
curl -s http://localhost:8000/docs > nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Backend API responds on localhost
) else (
    echo [ERROR] Backend API not responding
)
echo.
echo Testing Backend API (network):
curl -s http://192.168.12.196:8000/docs > nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Backend API responds on network IP
) else (
    echo [ERROR] Backend API not responding on network IP
)
echo.
echo ========================================
echo Firewall Check:
echo Checking if Windows Firewall might be blocking...
netsh advfirewall show currentprofile | findstr "State"
echo.
echo ========================================
echo To access from other devices:
echo   Backend API: http://192.168.12.196:8000
echo   Frontend Kiosk: http://192.168.12.196:5173
echo.
echo If connection fails from other devices:
echo   1. Run setup_firewall.bat as Administrator
echo   2. Check Windows Firewall settings
echo   3. Make sure devices are on same network (192.168.12.x)
echo.
pause

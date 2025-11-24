@echo off
echo Setting up Windows Firewall rules for Excede Kiosk...
echo.
echo This will allow incoming connections on ports 8000 and 5173
echo You may need to run this as Administrator
echo.
pause

netsh advfirewall firewall add rule name="Excede Backend API" dir=in action=allow protocol=TCP localport=8000
netsh advfirewall firewall add rule name="Excede Kiosk Frontend" dir=in action=allow protocol=TCP localport=5173

echo.
echo Firewall rules added successfully!
echo.
echo Backend API: http://192.168.12.196:8000
echo Frontend Kiosk: http://192.168.12.196:5173
echo.
pause

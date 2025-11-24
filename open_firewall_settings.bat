@echo off
echo Opening Windows Firewall Advanced Settings...
echo.
echo You need to add inbound rules for:
echo   - Port 8000 (Excede Backend API)
echo   - Port 5173 (Excede Kiosk Frontend)
echo.
echo Instructions:
echo 1. Click "Inbound Rules" in the left panel
echo 2. Click "New Rule..." in the right panel
echo 3. Select "Port" and click Next
echo 4. Select "TCP" and enter "8000" in Specific local ports
echo 5. Click Next, select "Allow the connection"
echo 6. Click Next, check all profiles (Domain, Private, Public)
echo 7. Click Next, name it "Excede Backend API"
echo 8. Repeat steps 2-7 for port 5173 (name it "Excede Kiosk Frontend")
echo.
pause
wf.msc

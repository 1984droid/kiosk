@echo off
echo Stopping data refresher service...
taskkill /F /IM python.exe /FI "WINDOWTITLE eq data_refresher*" 2>nul

echo Waiting 2 seconds...
timeout /t 2 /nobreak >nul

echo Starting data refresher service...
start "data_refresher" python data_refresher_service.py

echo Data refresher service restarted!
echo Check logs\data_refresher_stderr.log for output
pause

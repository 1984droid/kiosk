@echo off
echo Starting ExcedeBackend API Server on local network...
echo.
echo Backend will be accessible at:
echo   - Local: http://localhost:8000
echo   - Network: http://YOUR_IP_ADDRESS:8000
echo.
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

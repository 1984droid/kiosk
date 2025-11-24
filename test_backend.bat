@echo off
echo Testing backend health...
echo.

echo 1. Testing /docs endpoint...
curl -s http://localhost:8000/docs --max-time 2 > nul && echo [OK] Docs endpoint responding || echo [FAIL] Docs endpoint not responding
echo.

echo 2. Testing /api/v1/meta/branches endpoint...
curl -s http://localhost:8000/api/v1/meta/branches --max-time 2 > nul && echo [OK] Branches endpoint responding || echo [FAIL] Branches endpoint not responding
echo.

echo 3. Testing /api/v1/kiosk/shop-floor?branch_id=140 endpoint...
curl -s http://localhost:8000/api/v1/kiosk/shop-floor?branch_id=140 --max-time 5 > nul && echo [OK] Shop floor endpoint responding || echo [FAIL] Shop floor endpoint HANGING or timing out
echo.

echo.
echo If shop floor endpoint is hanging, restart the backend server.
pause

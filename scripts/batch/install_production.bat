@echo off
echo ============================================================
echo Installing Production Dependencies
echo ============================================================
echo.
echo Installing Python packages for production deployment...
echo.

python -m pip install --upgrade pip
python -m pip install -r requirements-production.txt

echo.
echo ============================================================
echo Installation Complete!
echo ============================================================
echo.
echo You can now start the production server with:
echo   start_production.bat
echo.
pause

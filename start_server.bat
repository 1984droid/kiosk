@echo off
REM Start ExcedeBackend FastAPI Server
REM This batch file is used by the Windows Service

cd /d C:\NextGenProjects\ExcedeBackend
call .venv\Scripts\activate.bat
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --log-level info

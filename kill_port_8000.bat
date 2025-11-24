@echo off
echo Killing processes using port 8000...

for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING') do (
    echo Found process %%a on port 8000
    taskkill /F /PID %%a
)

echo Done!
pause

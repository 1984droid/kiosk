@echo off
echo Killing processes using port 5173...

for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5173 ^| findstr LISTENING') do (
    echo Found process %%a on port 5173
    taskkill /F /PID %%a
)

echo Done!
pause

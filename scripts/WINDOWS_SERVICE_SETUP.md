# Windows Service Setup Guide

This guide will help you set up the ExcedeBackend FastAPI server as a Windows Service that runs automatically in the background.

## Prerequisites

- Windows 10 or Windows Server
- Administrator access
- ExcedeBackend installed at `C:\NextGenProjects\ExcedeBackend`

## Option 1: Using NSSM (Recommended)

NSSM (Non-Sucking Service Manager) is the easiest way to run the FastAPI server as a Windows Service.

### Step 1: Download NSSM

1. Download NSSM from: https://nssm.cc/download
2. Extract the ZIP file
3. Copy `nssm.exe` from the `win64` folder to `C:\Windows\System32\`

### Step 2: Install the Service

Open PowerShell as Administrator and run:

```powershell
# Navigate to project directory
cd C:\NextGenProjects\ExcedeBackend

# Install the service
nssm install ExcedeBackend "C:\NextGenProjects\ExcedeBackend\.venv\Scripts\python.exe" "-m uvicorn app.main:app --host 0.0.0.0 --port 8000"

# Set the working directory
nssm set ExcedeBackend AppDirectory "C:\NextGenProjects\ExcedeBackend"

# Set service to start automatically
nssm set ExcedeBackend Start SERVICE_AUTO_START

# Set service description
nssm set ExcedeBackend Description "ExcedeBackend FastAPI Server - Invoice Sync Service"

# Configure output logging
nssm set ExcedeBackend AppStdout "C:\NextGenProjects\ExcedeBackend\logs\service_stdout.log"
nssm set ExcedeBackend AppStderr "C:\NextGenProjects\ExcedeBackend\logs\service_stderr.log"

# Rotate logs (10MB max, keep 3 rotations)
nssm set ExcedeBackend AppStdoutCreationDisposition 4
nssm set ExcedeBackend AppStderrCreationDisposition 4
nssm set ExcedeBackend AppRotateFiles 1
nssm set ExcedeBackend AppRotateOnline 1
nssm set ExcedeBackend AppRotateBytes 10485760

# Start the service
nssm start ExcedeBackend
```

### Step 3: Verify Service is Running

```powershell
# Check service status
Get-Service ExcedeBackend

# Check if API is responding
Invoke-RestMethod -Uri "http://localhost:8000/health" -Method Get
```

### Managing the Service

```powershell
# Start the service
nssm start ExcedeBackend

# Stop the service
nssm stop ExcedeBackend

# Restart the service
nssm restart ExcedeBackend

# Check service status
nssm status ExcedeBackend

# Remove the service (if needed)
nssm remove ExcedeBackend confirm
```

## Option 2: Using Windows Task Scheduler (Alternative)

If you prefer not to use NSSM, you can use Task Scheduler to run the server.

### Create the Scheduled Task

Open PowerShell as Administrator and run:

```powershell
# Create action to run the batch file
$action = New-ScheduledTaskAction -Execute "C:\NextGenProjects\ExcedeBackend\start_server.bat" -WorkingDirectory "C:\NextGenProjects\ExcedeBackend"

# Create trigger to start at system startup
$trigger = New-ScheduledTaskTrigger -AtStartup

# Create settings
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1)

# Register the task
Register-ScheduledTask -TaskName "ExcedeBackend Server" -Action $action -Trigger $trigger -Settings $settings -User "SYSTEM" -RunLevel Highest -Description "Runs ExcedeBackend FastAPI server at startup"
```

### Start the Task Manually

```powershell
Start-ScheduledTask -TaskName "ExcedeBackend Server"
```

## Monitoring the Service

### View Real-Time Logs

Open a new PowerShell window and run:

```powershell
powershell -ExecutionPolicy Bypass -File "C:\NextGenProjects\ExcedeBackend\scripts\monitor_logs.ps1"
```

This will show:
- Recent log entries (last 20 lines)
- Real-time updates as they happen
- Color-coded by severity (Red=Error, Yellow=Warning, Green=Success, Cyan=Info)

### View Service Logs

If using NSSM:
```powershell
Get-Content C:\NextGenProjects\ExcedeBackend\logs\service_stdout.log -Tail 50
Get-Content C:\NextGenProjects\ExcedeBackend\logs\service_stderr.log -Tail 50
```

### Check if Server is Running

```powershell
# Check if port 8000 is listening
Test-NetConnection -ComputerName localhost -Port 8000

# Check API health
Invoke-RestMethod -Uri "http://localhost:8000/health" -Method Get
```

## Troubleshooting

### Service won't start

1. Check the error logs:
   ```powershell
   Get-Content C:\NextGenProjects\ExcedeBackend\logs\service_stderr.log -Tail 50
   ```

2. Verify Python virtual environment exists:
   ```powershell
   Test-Path C:\NextGenProjects\ExcedeBackend\.venv\Scripts\python.exe
   ```

3. Try running manually first:
   ```powershell
   cd C:\NextGenProjects\ExcedeBackend
   .venv\Scripts\activate
   python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```

### Port 8000 already in use

Check what's using port 8000:
```powershell
Get-NetTCPConnection -LocalPort 8000 | Select-Object OwningProcess
Get-Process -Id <ProcessId>
```

### Service crashes/stops

1. Check Windows Event Viewer: Application logs
2. Review service error logs
3. Increase restart attempts:
   ```powershell
   nssm set ExcedeBackend AppThrottle 5000
   nssm set ExcedeBackend AppExit Default Restart
   ```

## Firewall Configuration

If accessing from other machines, allow port 8000:

```powershell
New-NetFirewallRule -DisplayName "ExcedeBackend API" -Direction Inbound -LocalPort 8000 -Protocol TCP -Action Allow
```

## Auto-Start Configuration

### NSSM (Already configured above)
Service is set to start automatically with `SERVICE_AUTO_START`

### Task Scheduler
Task is set to trigger `AtStartup`

## Testing the Complete Setup

1. **Start the service**
2. **Open log monitor** in a separate PowerShell window:
   ```powershell
   powershell -ExecutionPolicy Bypass -File "C:\NextGenProjects\ExcedeBackend\scripts\monitor_logs.ps1"
   ```
3. **Run a test sync**:
   ```powershell
   powershell -ExecutionPolicy Bypass -File "C:\NextGenProjects\ExcedeBackend\scripts\test_sync.ps1"
   ```
4. **Watch the logs** in the monitor window to see the sync happen in real-time

## Next Steps

Once the service is running:

1. Set up the scheduled invoice sync task (see `SCHEDULER_SETUP.md`)
2. Configure `sync_invoices.ps1` with your customer IDs and settings
3. Test the scheduled sync
4. Monitor the logs regularly

## Useful Commands

```powershell
# Service status
Get-Service ExcedeBackend

# API health check
Invoke-RestMethod http://localhost:8000/health

# View recent logs
Get-Content C:\NextGenProjects\ExcedeBackend\logs\scheduler.log -Tail 50

# Monitor logs in real-time
powershell -File scripts\monitor_logs.ps1

# Restart service
Restart-Service ExcedeBackend

# View service info
Get-Service ExcedeBackend | Format-List *
```

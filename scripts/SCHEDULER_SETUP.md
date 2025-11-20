# Windows Task Scheduler Setup

This guide explains how to set up automatic invoice syncing using Windows Task Scheduler.

## Prerequisites

1. FastAPI server must be running (either as a service or in the background)
2. PowerShell script is located at: `C:\NextGenProjects\ExcedeBackend\scripts\sync_invoices.ps1`

## Method 1: Using Task Scheduler GUI

1. **Open Task Scheduler**
   - Press `Win + R`
   - Type `taskschd.msc`
   - Press Enter

2. **Create a New Task**
   - In the right panel, click "Create Task..." (not "Create Basic Task")
   - Name: `Excede Invoice Sync`
   - Description: `Automatically sync invoices from Excede to AutoIntegrate`
   - Select "Run whether user is logged on or not"
   - Check "Run with highest privileges"

3. **Triggers Tab**
   - Click "New..."
   - Begin the task: `On a schedule`
   - Settings: Choose your schedule (e.g., Daily at 2:00 AM)
   - Click "OK"

4. **Actions Tab**
   - Click "New..."
   - Action: `Start a program`
   - Program/script: `powershell.exe`
   - Add arguments: `-ExecutionPolicy Bypass -File "C:\NextGenProjects\ExcedeBackend\scripts\sync_invoices.ps1"`
   - Start in: `C:\NextGenProjects\ExcedeBackend`
   - Click "OK"

5. **Conditions Tab** (optional)
   - Uncheck "Start the task only if the computer is on AC power" if you want it to run on battery

6. **Settings Tab**
   - Check "Allow task to be run on demand"
   - Check "Run task as soon as possible after a scheduled start is missed"
   - If the task fails, restart every: `5 minutes`
   - Attempt to restart up to: `3 times`

7. **Click "OK"** to save the task
   - You may be prompted to enter your Windows password

## Method 2: Using Command Line (PowerShell as Administrator)

```powershell
# Create the scheduled task
$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument '-ExecutionPolicy Bypass -File "C:\NextGenProjects\ExcedeBackend\scripts\sync_invoices.ps1"' -WorkingDirectory "C:\NextGenProjects\ExcedeBackend"

$trigger = New-ScheduledTaskTrigger -Daily -At 2:00AM

$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable

Register-ScheduledTask -TaskName "Excede Invoice Sync" -Action $action -Trigger $trigger -Settings $settings -Description "Automatically sync invoices from Excede to AutoIntegrate" -User "SYSTEM" -RunLevel Highest
```

## Testing the Task

1. **Manual Test**
   - Right-click the task in Task Scheduler
   - Click "Run"
   - Check the log file: `C:\NextGenProjects\ExcedeBackend\logs\scheduler.log`

2. **Check Logs**
   ```powershell
   Get-Content C:\NextGenProjects\ExcedeBackend\logs\scheduler.log -Tail 50
   ```

## Customizing the Sync

Edit `sync_invoices.ps1` to customize:

- **Customer IDs**: Change the `customer_ids` array
  ```powershell
  customer_ids = @("100106", "10725", "12345")
  ```

- **Schedule**: Modify the trigger in Task Scheduler

- **Dry Run Mode**: Set `dry_run = $true` to test without making changes

- **Configuration**: Update the `config` section with your AutoIntegrate settings

## Troubleshooting

### Task runs but nothing happens
- Check if the FastAPI server is running: `http://localhost:8000/health`
- Review the log file for errors

### "Execution Policy" error
- The script uses `-ExecutionPolicy Bypass` which should work
- If issues persist, run: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`

### Task fails to start
- Ensure the paths are correct
- Check that the user account has permissions
- Try running the script manually first

### API not available
- Make sure the FastAPI server is running before the task executes
- Consider setting up FastAPI as a Windows service using NSSM

## Running FastAPI as a Windows Service (Recommended)

To ensure the API is always available:

1. **Download NSSM** (Non-Sucking Service Manager)
   - https://nssm.cc/download

2. **Install as service**
   ```cmd
   nssm install ExcedeBackend "C:\NextGenProjects\ExcedeBackend\.venv\Scripts\python.exe" "-m uvicorn app.main:app --host 0.0.0.0 --port 8000"
   nssm set ExcedeBackend AppDirectory "C:\NextGenProjects\ExcedeBackend"
   nssm start ExcedeBackend
   ```

3. **Verify service is running**
   ```powershell
   Get-Service ExcedeBackend
   ```

## Logs

All sync operations are logged to:
- `C:\NextGenProjects\ExcedeBackend\logs\scheduler.log`

Log rotation is not automatic - consider setting up log rotation if needed.

# Service Management Guide

## 🎯 Quick Answer: How to Get Your Terminal Back

### **If You Closed the Terminal:**

**Option 1: Just Restart It** (Simplest)
```powershell
cd C:\NextGenProjects\ExcedeBackend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Option 2: Run as Windows Service** (Best for Production)
See instructions below - the service runs in background even after closing terminal!

---

## 🔧 Running Options

### **Option A: Manual Terminal (Development)**

**Pros:** Easy to see logs, easy to stop/restart
**Cons:** Closes when you close the terminal

```powershell
# Navigate to project
cd C:\NextGenProjects\ExcedeBackend

# Activate virtual environment (if needed)
.venv\Scripts\Activate.ps1

# Run the server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**To view in another terminal while it's running:**
- Just open a new terminal/PowerShell window
- The original terminal stays open with logs

**To stop:**
- Press `Ctrl+C` in the terminal

---

### **Option B: Windows Service (Production)**

**Pros:**
- Runs in background
- Starts automatically on boot
- Doesn't close when you close terminal
- Auto-restarts on failure

**Cons:** Requires admin rights to install

#### **Install as Windows Service:**

1. **Open PowerShell as Administrator**
   - Right-click PowerShell → "Run as Administrator"

2. **Run the setup script:**
   ```powershell
   cd C:\NextGenProjects\ExcedeBackend
   .\scripts\setup_service.ps1
   ```

3. **The script will:**
   - Install NSSM (if needed)
   - Create the service
   - Start it automatically
   - Set it to start on boot

#### **Managing the Service:**

```powershell
# Check if service is running
nssm status ExcedeBackend

# Start service
nssm start ExcedeBackend

# Stop service
nssm stop ExcedeBackend

# Restart service (needed after code changes!)
nssm restart ExcedeBackend

# View service status
Get-Service ExcedeBackend
```

#### **View Service Logs:**

**Option 1: Monitor in real-time**
```powershell
cd C:\NextGenProjects\ExcedeBackend
.\scripts\monitor_logs.ps1
```

**Option 2: View recent logs**
```powershell
# Last 50 lines of output
Get-Content C:\NextGenProjects\ExcedeBackend\logs\service_stdout.log -Tail 50

# Last 50 lines of errors
Get-Content C:\NextGenProjects\ExcedeBackend\logs\service_stderr.log -Tail 50
```

**Option 3: Follow logs in real-time**
```powershell
# Like 'tail -f' in Linux
Get-Content C:\NextGenProjects\ExcedeBackend\logs\service_stdout.log -Wait -Tail 50
```

---

## 🔄 After Making Code Changes

### **If Running in Terminal:**
- Press `Ctrl+C` to stop
- Run the uvicorn command again
- Or use `--reload` flag (already included above) for auto-reload

### **If Running as Windows Service:**
```powershell
# Restart the service to load new code
nssm restart ExcedeBackend

# Or stop then start
nssm stop ExcedeBackend
nssm start ExcedeBackend
```

---

## 🆘 Troubleshooting

### **"Can't connect to http://localhost:8000"**

**Check if service is running:**
```powershell
# For terminal mode
# - Look for the terminal window with uvicorn running
# - Or check Task Manager for python.exe

# For service mode
nssm status ExcedeBackend
# or
Get-Service ExcedeBackend
```

**If not running, start it:**
```powershell
# Terminal mode
cd C:\NextGenProjects\ExcedeBackend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Service mode
nssm start ExcedeBackend
```

### **"Port 8000 already in use"**

**Find what's using port 8000:**
```powershell
netstat -ano | findstr :8000
```

**Kill the process:**
```powershell
# Get the PID from netstat output, then:
Stop-Process -Id <PID> -Force
```

### **"Service won't start"**

**Check error logs:**
```powershell
Get-Content C:\NextGenProjects\ExcedeBackend\logs\service_stderr.log -Tail 50
```

**Common issues:**
- Virtual environment path wrong
- Python dependencies missing
- Port already in use
- .env file missing

### **"How do I see what's happening?"**

**Terminal mode:** Logs show directly in terminal

**Service mode:**
```powershell
# Real-time monitoring
.\scripts\monitor_logs.ps1

# Or manually
Get-Content C:\NextGenProjects\ExcedeBackend\logs\service_stdout.log -Wait -Tail 50
```

---

## 📊 Checking Service Status

### **Quick Health Check:**
```powershell
# Test if API is responding
Invoke-RestMethod http://localhost:8000/health

# Should return:
# status  service
# ------  -------
# healthy excede-backend
```

### **Full Status Check:**
```powershell
# Service status
Get-Service ExcedeBackend | Format-List

# Process info
Get-Process | Where-Object {$_.ProcessName -like "*python*"}

# Check port
netstat -ano | findstr :8000
```

---

## 🎓 Recommended Setup

### **For Development:**
Use **Terminal Mode** - you can see logs immediately and restart quickly

### **For Production/Testing:**
Use **Windows Service** - it runs in background and auto-starts

### **Best of Both Worlds:**
1. Run as Windows Service normally
2. When debugging, stop the service and run in terminal mode
3. When done debugging, restart the service

---

## 🔗 Quick Reference Commands

| Task | Command |
|------|---------|
| **Check service status** | `nssm status ExcedeBackend` |
| **Start service** | `nssm start ExcedeBackend` |
| **Stop service** | `nssm stop ExcedeBackend` |
| **Restart service** | `nssm restart ExcedeBackend` |
| **View logs** | `.\scripts\monitor_logs.ps1` |
| **Check API health** | `Invoke-RestMethod http://localhost:8000/health` |
| **Run in terminal** | `python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000` |
| **View service logs** | `Get-Content logs\service_stdout.log -Tail 50` |
| **Stop terminal server** | `Ctrl+C` in the terminal |

---

## 💡 Pro Tips

1. **Use service mode for normal operation** - it won't close when you close terminal
2. **Use terminal mode for debugging** - easier to see what's happening
3. **Always restart service after code changes** - code isn't reloaded automatically in service mode
4. **Keep log monitor running** - opens in separate window, see what's happening in real-time
5. **Bookmark http://localhost:8000/docs** - easy access to API documentation

---

## 🚀 After Following This Guide

Your service will:
- ✅ Run in the background
- ✅ Start automatically on boot
- ✅ Restart if it crashes
- ✅ Have logs you can monitor
- ✅ Not close when you close the terminal

You can close all terminal windows and the API will keep running! 🎉

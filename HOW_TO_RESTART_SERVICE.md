# How to Get Your Service Back After Closing Terminal

## 🎯 The Simple Answer

### **If you just closed the terminal:**

Open a new PowerShell window and run:

```powershell
cd C:\NextGenProjects\ExcedeBackend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

That's it! Your service is back.

---

## ✨ The Better Way: Windows Service

**Install once, never worry about terminals again!**

### **One-Time Setup** (Run as Administrator):

```powershell
cd C:\NextGenProjects\ExcedeBackend
.\scripts\setup_service.ps1
```

### **After Setup, Your Service:**
- ✅ Runs in the background
- ✅ Starts automatically when Windows boots
- ✅ Doesn't close when you close terminal
- ✅ Auto-restarts if it crashes

---

## 🎮 Control the Service

After installing as a Windows Service, use these commands:

```powershell
# Check status
nssm status ExcedeBackend

# Start it
nssm start ExcedeBackend

# Stop it
nssm stop ExcedeBackend

# Restart it (after code changes!)
nssm restart ExcedeBackend
```

---

## 🔍 See What's Happening

### **View Logs:**
```powershell
cd C:\NextGenProjects\ExcedeBackend
.\scripts\monitor_logs.ps1
```

### **Check if API is Working:**
Open browser: http://localhost:8000/health

Or in PowerShell:
```powershell
Invoke-RestMethod http://localhost:8000/health
```

---

## 📋 Decision Tree

### **Should I run in Terminal or as a Service?**

**Use Terminal Mode if:**
- 🔧 You're actively developing/debugging
- 👀 You want to see logs immediately
- 🚀 You need to restart frequently

**Use Service Mode if:**
- 🏢 This is production/testing environment
- 💤 You want it running 24/7
- 🔄 You want auto-start on boot
- 🖥️ You need to close terminals

---

## 🆘 Emergency: Service Not Working?

### **Quick Diagnostic:**

```powershell
# 1. Is service running?
nssm status ExcedeBackend

# 2. Can you reach the API?
Invoke-RestMethod http://localhost:8000/health

# 3. Check for errors
Get-Content C:\NextGenProjects\ExcedeBackend\logs\service_stderr.log -Tail 20
```

### **Quick Fix:**

```powershell
# Stop service
nssm stop ExcedeBackend

# Start service
nssm start ExcedeBackend

# Check status
nssm status ExcedeBackend
```

### **If Service Mode Fails:**

Fall back to terminal mode:
```powershell
cd C:\NextGenProjects\ExcedeBackend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## 🔄 After Making Code Changes

### **Terminal Mode:**
- Press `Ctrl+C`
- Run uvicorn command again

### **Service Mode:**
```powershell
nssm restart ExcedeBackend
```

---

## 📞 Need More Help?

See detailed documentation:
- `SERVICE_MANAGEMENT.md` - Complete service guide
- `WIP_CHEAT_SHEET.md` - WIP report quick reference

---

## 🎓 Summary

**Closed terminal? Two options:**

1. **Quick:** Run uvicorn command again in new terminal
2. **Better:** Install as Windows Service (one-time setup)

**After installing as service:**
- Close all terminals - service keeps running
- Use `nssm restart ExcedeBackend` after code changes
- Use `.\scripts\monitor_logs.ps1` to see logs
- Never worry about closed terminals again!

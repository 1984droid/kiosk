# 📚 Quick Start Index - Find What You Need Fast

## 🎯 Common Questions

### **"How do I restart the service after closing terminal?"**
→ See: **`HOW_TO_RESTART_SERVICE.md`**

**Quick Answer:**
```powershell
cd C:\NextGenProjects\ExcedeBackend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

### **"How do I send WIP reports via email?"**
→ See: **`WIP_CHEAT_SHEET.md`**

**Quick Answer:** Paste this in your browser (no API key needed!):
```
http://127.0.0.1:8000/api/v1/wip/generate?email_to=your@email.com
```

---

### **"How do I choose which branches to include in WIP?"**
→ See: **`WIP_QUICK_REFERENCE.md`**

**Quick Answer:**
```
All branches:         ?email_to=your@email.com
One branch (140):     ?branch_ids=140&email_to=your@email.com
Multiple (140, 170):  ?branch_ids=140&branch_ids=170&email_to=your@email.com
```

---

### **"How do I access the digital dashboard?"**
→ See: **`WIP_CHEAT_SHEET.md`**

**Quick Answer:** Open in browser:
```
http://127.0.0.1:8000/dashboard/department/140/dwip
```
(Replace 140 with your department ID)

---

### **"How do I download a WIP PDF directly?"**
→ See: **`WIP_CHEAT_SHEET.md`**

**Quick Answer:** Open in browser:
```
http://127.0.0.1:8000/api/v1/wip/download/140
```
(Replace 140 with your branch ID)

---

### **"How do I run the service in the background?"**
→ See: **`SERVICE_MANAGEMENT.md`**

**Quick Answer:** Run as Administrator:
```powershell
cd C:\NextGenProjects\ExcedeBackend
.\scripts\setup_service.ps1
```

---

## 📖 Documentation Files

| File | What's Inside |
|------|---------------|
| **`WIP_CHEAT_SHEET.md`** | Copy/paste URLs for WIP reports - START HERE! |
| **`HOW_TO_RESTART_SERVICE.md`** | Simple guide to restart after closing terminal |
| **`SERVICE_MANAGEMENT.md`** | Complete guide to running as Windows Service |
| **`WIP_QUICK_REFERENCE.md`** | Common scenarios and troubleshooting |
| **`WIP_USAGE_GUIDE.md`** | Detailed documentation with all options |
| **This file** | Index to find everything quickly |

---

## 🚀 Quick Actions

### **Start the Service:**

**Terminal Mode:**
```powershell
cd C:\NextGenProjects\ExcedeBackend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Service Mode:**
```powershell
nssm start ExcedeBackend
```

---

### **Send WIP Report:**

**All branches:**
```
http://127.0.0.1:8000/api/v1/wip/generate?email_to=your@email.com
```

**Specific branch (140):**
```
http://127.0.0.1:8000/api/v1/wip/generate?branch_ids=140&email_to=your@email.com
```

---

### **View Digital Dashboard:**
```
http://127.0.0.1:8000/dashboard/department/140/dwip
```

---

### **Download PDF:**
```
http://127.0.0.1:8000/api/v1/wip/download/140
```

---

### **Check Service Health:**
```
http://127.0.0.1:8000/health
```

Or in PowerShell:
```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

---

### **View Service Logs:**
```powershell
cd C:\NextGenProjects\ExcedeBackend
.\scripts\monitor_logs.ps1
```

---

## 🎓 Learning Path

### **If you're new:**
1. Start with **`WIP_CHEAT_SHEET.md`** - Get WIP reports working
2. Read **`HOW_TO_RESTART_SERVICE.md`** - Understand service basics
3. Read **`SERVICE_MANAGEMENT.md`** - Set up Windows Service

### **If you need to:**
- **Send WIP reports** → `WIP_CHEAT_SHEET.md`
- **Troubleshoot WIP** → `WIP_QUICK_REFERENCE.md`
- **Understand all options** → `WIP_USAGE_GUIDE.md`
- **Manage the service** → `SERVICE_MANAGEMENT.md`
- **Restart after closing** → `HOW_TO_RESTART_SERVICE.md`

---

## 🔧 Common Commands

```powershell
# Start service (terminal mode)
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Service commands (Windows Service mode)
nssm status ExcedeBackend    # Check status
nssm start ExcedeBackend     # Start service
nssm stop ExcedeBackend      # Stop service
nssm restart ExcedeBackend   # Restart service (after code changes!)

# View logs
.\scripts\monitor_logs.ps1

# Check health
Invoke-RestMethod http://localhost:8000/health
```

---

## 🎯 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Closed terminal, need to restart | `HOW_TO_RESTART_SERVICE.md` |
| "Method Not Allowed" error | Restart server, endpoint now supports GET |
| Can't find WIP endpoint in docs | Go to http://localhost:8000/docs, look for "wip" section |
| Want to send to specific branches | Add `?branch_ids=140` to URL |
| Need digital dashboard | Use `/dashboard/department/{id}/dwip` |
| Service won't start | Check logs: `Get-Content logs\service_stderr.log -Tail 20` |

---

## 📞 Support

All documentation is in the project root:
- `C:\NextGenProjects\ExcedeBackend\`

Browse to the appropriate file based on what you need!

---

## 🎉 What's New

### **Recent Changes:**
- ✅ WIP endpoints now support GET requests (can use browser directly!)
- ✅ Digital WIP renamed to DWIP
- ✅ Comprehensive documentation added
- ✅ Service management guides created

### **Breaking Changes:**
- Digital WIP URL changed: `/wip` → `/dwip`
- Old route: `/dashboard/department/{id}/wip`
- New route: `/dashboard/department/{id}/dwip`

---

## 🚀 TL;DR

**Restart service:**
```powershell
cd C:\NextGenProjects\ExcedeBackend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Send WIP via browser:**
```
http://127.0.0.1:8000/api/v1/wip/generate?email_to=your@email.com
```

**View digital dashboard:**
```
http://127.0.0.1:8000/dashboard/department/140/dwip
```

**That's all you need to get started!** 🎊

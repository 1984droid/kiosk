# WIP Report Cheat Sheet

## 🚀 Super Quick Start

**Restart your API server first to load the changes!**

✨ **No API key needed!** Just paste these URLs into your browser.

### Copy/Paste These URLs Into Your Browser:

#### ✅ Your Example (All Branches):
```
http://127.0.0.1:8000/api/v1/wip/generate?email_to=joshv@advfleet.com
```

#### Send to Multiple People:
```
http://127.0.0.1:8000/api/v1/wip/generate?email_to=joshv@advfleet.com;manager@company.com
```

#### Only Branch 140:
```
http://127.0.0.1:8000/api/v1/wip/generate?branch_ids=140&email_to=joshv@advfleet.com
```

#### Multiple Branches (140 and 170):
```
http://127.0.0.1:8000/api/v1/wip/generate?branch_ids=140&branch_ids=170&email_to=joshv@advfleet.com
```

#### Test Mode (Don't Actually Send):
```
http://127.0.0.1:8000/api/v1/wip/generate?email_to=joshv@advfleet.com&dry_run=true
```

---

## 📥 Direct Download (No Email)

#### Download PDF for Branch 140:
```
http://127.0.0.1:8000/api/v1/wip/download/140
```

---

## 📺 Digital Dashboard (DWIP)

#### View Live Dashboard for Department 140:
```
http://127.0.0.1:8000/dashboard/department/140/dwip
```

---

## 🛠️ What Changed

- ✅ **API Key Removed:** No authentication needed for WIP generation and downloads
- ✅ **GET Requests Enabled:** Can now use URLs directly in your browser
- ✅ **Before:** Got "Method Not Allowed" and "Invalid or missing API key"
- ✅ **Now:** Just paste the URL and it works!

---

## ⚙️ Required Setup

Make sure these are in your `.env` file:

```bash
API_SMTP_HOST=smtp.office365.com
API_SMTP_PORT=587
API_SMTP_USER=your-email@advfleet.com
API_SMTP_PASSWORD=your-password
```

---

## 📋 Parameters Quick Reference

| Parameter | What it does | Example |
|-----------|--------------|---------|
| `email_to` | Who gets the email | `joshv@advfleet.com` or `email1@x.com;email2@x.com` |
| `branch_ids` | Which branches (leave empty = all) | `140` or `140&branch_ids=170` |
| `dry_run` | Test without sending | `true` or `false` |
| `include_stats` | Add stats to email | `true` or `false` (default: true) |
| `consolidate` | Combine PDFs in one email | `true` or `false` (default: true) |

---

## 🎯 Most Common Use Cases

1. **"Email me all WIPs"** → Just use the email_to parameter
2. **"Email me only branch 140"** → Add `branch_ids=140`
3. **"Test first before sending"** → Add `dry_run=true`
4. **"Download instead of email"** → Use `/download/140` endpoint
5. **"Live view on TV"** → Use `/dashboard/department/140/dwip`

---

## 🔄 After Making Changes

**Restart your API server** for changes to take effect:
```bash
# Stop the server (Ctrl+C) then restart it
python -m uvicorn app.main:app --reload
```

Then try the URL again!

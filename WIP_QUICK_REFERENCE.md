# WIP Quick Reference Guide

## 🎯 Quick Answer: How to Choose Which WIPs to Send

**✨ Just paste these URLs directly into your browser! ✨**

### Send WIPs for **ALL** branches:
```
http://localhost:8000/api/v1/wip/generate?email_to=your@email.com
```

### Send WIPs for **SPECIFIC** branches (e.g., 140 and 170):
```
http://localhost:8000/api/v1/wip/generate?branch_ids=140&branch_ids=170&email_to=your@email.com
```

### Send WIP for **ONE** branch only (e.g., 140):
```
http://localhost:8000/api/v1/wip/generate?branch_ids=140&email_to=your@email.com
```

**Example (copy/paste this):**
```
http://127.0.0.1:8000/api/v1/wip/generate?email_to=joshv@advfleet.com
```

---

## 📊 Access Methods

### 1. **Email WIP Reports** (Print Version)

**Endpoint:** `GET/POST /api/v1/wip/generate`

**Via Browser (Direct URL - EASIEST!):**
Just paste this in your browser address bar and hit Enter!
```
http://localhost:8000/api/v1/wip/generate?email_to=your@email.com
```

**Via Swagger UI:**
1. Go to `http://localhost:8000/docs`
2. Scroll to "wip" section
3. Click `/api/v1/wip/generate`
4. Click "Try it out"
5. Enter parameters and click "Execute"

**Parameters:**
- `branch_ids`: Which branches? (Leave empty = ALL branches)
  - Example: `["140", "170"]` for branches 140 and 170
  - Example: `["140"]` for just branch 140
  - Leave empty or null for ALL branches
- `email_to`: Email addresses (separated by `;` or `,`)
  - Example: `manager@company.com;team@company.com`
- `dry_run`: Test mode (set to `true` to test without sending)

### 2. **Direct Download** (Print Version)

**Endpoint:** `GET /api/v1/wip/download/{branch_id}`

**Via Browser:**
```
http://localhost:8000/api/v1/wip/download/140
```
Replace `140` with your branch ID.

### 3. **Digital Dashboard** (DWIP - Live View)

**Via Browser:**
```
http://localhost:8000/dashboard/department/140/dwip
```
Replace `140` with your department ID.

- Auto-refreshes every hour
- Real-time metrics
- Color-coded by age

---

## 💡 Common Scenarios

### Scenario 1: Weekly email to management
```
# Every Monday, email all WIPs to management (paste in browser)
http://localhost:8000/api/v1/wip/generate?email_to=manager@company.com;boss@company.com
```

### Scenario 2: Department-specific reports
```
# Email only branch 140's WIP to that department (paste in browser)
http://localhost:8000/api/v1/wip/generate?branch_ids=140&email_to=dept140@company.com
```

### Scenario 3: Quick download for meeting
```
# Visit in browser to download immediately
http://localhost:8000/api/v1/wip/download/140
```

### Scenario 4: Live display on monitor
```
# Open in browser and leave running (auto-refreshes)
http://localhost:8000/dashboard/department/140/dwip
```

### Scenario 5: Test before sending to everyone
```
# Use dry_run=true to test (paste in browser)
http://localhost:8000/api/v1/wip/generate?branch_ids=140&email_to=test@company.com&dry_run=true
```

---

## 🔧 Finding the Endpoint in OpenAPI Docs

**If you can't see the `/api/v1/wip/generate` endpoint:**

1. Make sure your API server is running
2. Go to `http://localhost:8000/docs`
3. Look for the **"wip"** section (should be near the bottom)
4. The section should contain:
   - `GET /api/v1/wip/data` - Get raw WIP data
   - `GET /api/v1/wip/stats` - Get statistics
   - **`POST /api/v1/wip/generate`** ← This is what you want for emailing
   - `GET /api/v1/wip/download/{branch_id}` - Direct download

5. If you still don't see it:
   - Restart your API server
   - Clear your browser cache
   - Check that the code changes have been deployed

---

## 📧 Email Configuration

Make sure these are set in your `.env` file:

```bash
API_SMTP_HOST=smtp.office365.com
API_SMTP_PORT=587
API_SMTP_USER=your-email@company.com
API_SMTP_PASSWORD=your-password
```

---

## 🎨 WIP vs DWIP

| Feature | WIP (Print) | DWIP (Digital) |
|---------|-------------|----------------|
| Format | PDF | Web Dashboard |
| Access | Email or Download | Browser URL |
| Updates | On-demand generation | Auto-refresh (hourly) |
| Best For | Reports, records, email | Live monitoring, TV displays |
| Endpoints | `/generate`, `/download` | `/dashboard/department/{id}/dwip` |

---

## 🆘 Quick Troubleshooting

**Problem:** Getting "Method Not Allowed" in browser
- **Solution:** Fixed! The endpoint now accepts GET requests, so you can paste URLs directly in your browser

**Problem:** Getting "Invalid or missing API key"
- **Solution:** Fixed! API key no longer required for WIP generation and downloads

**Problem:** Can't see endpoint in Swagger docs
- **Solution:** Restart API server, refresh browser

**Problem:** Emails not sending
- **Solution:** Check `.env` SMTP settings, use `dry_run=true` to test

**Problem:** "No WIP data found"
- **Solution:** Check if branch ID exists and has open orders

**Problem:** Want to send to multiple people
- **Solution:** Use semicolons: `email_to=person1@company.com;person2@company.com;person3@company.com`

**Problem:** Want to test without spamming everyone
- **Solution:** Add `dry_run=true` parameter

---

## 📞 Support

For detailed documentation, see: `WIP_USAGE_GUIDE.md`

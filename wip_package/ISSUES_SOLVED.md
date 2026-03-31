# Issues Encountered and Solved

## Issue 1: SDK Timeout Configuration Error

### Problem
WIP report generation was failing with timeout errors after ~20 seconds when trying to fetch large datasets.

### Root Cause
The `.env` file had the wrong environment variable name:
```bash
# WRONG:
EXCEDE_REQUEST_TIMEOUT_SECONDS=20

# The SDK expects:
EXCEDE_REQUEST_TIMEOUT=120
```

The SDK's `config.py` uses Pydantic settings with `env_prefix="EXCEDE_"` and maps:
```python
request_timeout: float = 20.0  # Maps to EXCEDE_REQUEST_TIMEOUT
```

Because the variable name was wrong (`_SECONDS` suffix), the SDK defaulted to 20 seconds, causing large WIP queries to timeout.

### Solution
Changed `.env` line 23:
```bash
EXCEDE_REQUEST_TIMEOUT=120
```

### Files Modified
- `.env` (line 23)

### Verification
```bash
python -c "from excede_sdk.config import Settings; s = Settings(); print(f'Timeout: {s.request_timeout}')"
# Output: Timeout: 120.0
```

---

## Issue 2: Batch Script Wrong Python Path

### Problem
Running `send_wip_teegardin.bat` failed with "No module named 'app'".

### Root Cause
The batch file was using the system Python instead of the virtual environment Python:
```batch
# WRONG:
C:\Python314\python.exe scripts\send_wip_emails_scheduled.py
```

The virtual environment has all dependencies installed; system Python doesn't.

### Solution
Changed to use virtual environment Python:
```batch
# CORRECT:
.venv\Scripts\python.exe scripts\workflows\send_wip_emails_scheduled.py
```

### Files Modified
- `scripts/batch/send_wip_teegardin.bat` (line 8)

---

## Issue 3: Batch Script Wrong Script Path

### Problem
Script path in batch file was incorrect - file not found error.

### Root Cause
Script was moved to `workflows/` subdirectory but batch file still referenced old path:
```batch
# WRONG:
scripts\send_wip_emails_scheduled.py

# Actual location:
scripts\workflows\send_wip_emails_scheduled.py
```

### Solution
Updated batch file with correct path:
```batch
.venv\Scripts\python.exe scripts\workflows\send_wip_emails_scheduled.py --group daily_teegardin
```

### Files Modified
- `scripts/batch/send_wip_teegardin.bat` (line 8)

---

## Issue 4: Python Import Path Calculation Error

### Problem
When running `send_wip_emails_scheduled.py` directly, got:
```
ModuleNotFoundError: No module named 'app'
```

### Root Cause
The script's sys.path manipulation was wrong:
```python
# WRONG (from scripts/workflows/send_wip_emails_scheduled.py):
sys.path.insert(0, str(Path(__file__).parent.parent))
# This resolves to: /path/to/scripts/
# But needs: /path/to/ExcedeBackend/
```

Path calculation:
- `__file__` = `scripts/workflows/send_wip_emails_scheduled.py`
- `.parent` = `scripts/workflows/`
- `.parent.parent` = `scripts/` ❌
- `.parent.parent.parent` = `ExcedeBackend/` ✅

### Solution
Changed line 54:
```python
# CORRECT:
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
```

### Files Modified
- `scripts/workflows/send_wip_emails_scheduled.py` (line 54)

---

## Issue 5: Service Not Found Error

### Problem
PowerShell restart script failed with:
```
Cannot find any service with service name 'ExcedeBackend'
```

### Root Cause
The Windows service is named `ExcedeBackendAPI`, not `ExcedeBackend`.

### Solution
Service is managed via NSSM (Non-Sucking Service Manager):
```bash
# Check status:
nssm status ExcedeBackendAPI

# Restart (requires admin):
nssm restart ExcedeBackendAPI
```

Or use the existing batch script as admin:
```batch
C:\NextGenProjects\ExcedeBackend\scripts\batch\start_redis_and_services.bat
```

---

## Lessons Learned

### 1. Environment Variable Naming is Critical
- Pydantic Settings uses exact env var names with prefixes
- No fuzzy matching - `EXCEDE_REQUEST_TIMEOUT` ≠ `EXCEDE_REQUEST_TIMEOUT_SECONDS`
- Always verify env vars are being read: `Settings().field_name`

### 2. Virtual Environments Must Be Used
- Never use system Python for project scripts
- Always use `.venv\Scripts\python.exe` (Windows) or `.venv/bin/python` (Unix)

### 3. Path Calculations from Scripts
- `Path(__file__)` gives the script's location
- Count `.parent` calls carefully based on directory depth
- Formula: `depth_of_script_from_root` = number of `.parent` calls

### 4. Windows Service Names
- Document actual service names
- NSSM services may have different names than expected
- Use `nssm status ServiceName` to verify

### 5. Timeout Values for Large Datasets
- 20 seconds is too short for queries returning 1000+ records
- WIP reports with 6 branches can have 500-2000 open orders
- Recommend 120-300 seconds for production
- Consider per-branch queries instead of one large query if still too slow

---

## Debug Commands Used

```bash
# Check timeout setting
python -c "from excede_sdk.config import Settings; s = Settings(); print(f'Timeout: {s.request_timeout}')"

# Find files
find . -name "*wip*" -type f | grep -v __pycache__

# Check service status
nssm status ExcedeBackendAPI

# Test script imports
python -c "import sys; sys.path.insert(0, '.'); from app.core.config import get_api_settings; print('OK')"

# View recent logs
tail -n 100 logs/backend_stderr.log

# Check for timeout errors
grep -i "timeout" logs/backend_stderr.log | tail -20
```

---

## Performance Notes

### WIP Query Performance
With `fetch_all=True` and no branch filter:
- Query: `where="Posted eq 0"` (all open orders across all branches)
- Typical result: 500-2000 records
- Pagination: 200 records/page = 3-10 API calls
- Time: 30 seconds - 2 minutes (depends on Excede API response time)

### Optimization Strategies
1. **Per-branch queries**: Query each branch separately instead of all at once
2. **Increase timeout**: Use 180-300 seconds for very large datasets
3. **Caching**: Cache results for 15-30 minutes for dashboard views
4. **Limit records**: Don't use `fetch_all=True` for interactive queries

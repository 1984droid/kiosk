"""Test employee punch sync"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import time

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Load env
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

# Add parent to path
parent_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(parent_dir))

import django
django.setup()

from excede_sdk.client import ExcedeClient
from excede_sdk.config import Settings
from core.services.excede_client import ExcedeAPIClient
from core.services.excede_sync import ExcedeSyncService
from core.models import EmployeePunch, Employee

print('=' * 80)
print('Testing Employee Punch Sync')
print('=' * 80)

settings = Settings()
client = ExcedeClient(settings)
api_client = ExcedeAPIClient(client)
sync_service = ExcedeSyncService(api_client)

# Test 1: Sync punches for last 7 days
print('\n[Test 1] Syncing employee punches for last 7 days...')
where = 'DateStart ge DateTime(2026,3,11)'
print(f'WHERE: {where}\n')

start = time.time()
count = sync_service.sync_employee_punches(where=where, limit=10000)
elapsed = time.time() - start

print(f'\nSynced {count} punches in {elapsed:.2f} seconds')

# Check database
total_punches = EmployeePunch.objects.count()
print(f'Total punches in database: {total_punches}')

# Get sample punches
if total_punches > 0:
    print('\n' + '=' * 80)
    print('Sample Punches:')
    print('=' * 80)

    # Show 5 most recent punches
    recent = EmployeePunch.objects.order_by('-date_start')[:5]
    for punch in recent:
        status = "OPEN" if punch.is_clocked_in else f"CLOSED ({punch.duration_hours}h)"
        print(f"\n  Punch #{punch.id}")
        print(f"  Employee: {punch.emp_id}")
        print(f"  Type: {punch.punch_type}")
        print(f"  Start: {punch.date_start}")
        print(f"  End: {punch.date_end or 'Still clocked in'}")
        print(f"  Duration: {punch.duration_hours} hours")
        print(f"  Status: {status}")
        if punch.description:
            print(f"  Description: {punch.description}")

    # Show stats by punch type
    print('\n' + '=' * 80)
    print('Punch Type Distribution:')
    print('=' * 80)

    from django.db.models import Count
    type_stats = EmployeePunch.objects.values('punch_type').annotate(
        count=Count('id')
    ).order_by('-count')

    for stat in type_stats[:10]:
        print(f"  Type {stat['punch_type']}: {stat['count']} punches")

    # Show currently clocked in employees
    print('\n' + '=' * 80)
    print('Currently Clocked In:')
    print('=' * 80)

    clocked_in = EmployeePunch.objects.filter(date_end__isnull=True).select_related('emp_id')
    if clocked_in.exists():
        for punch in clocked_in:
            print(f"  {punch.emp_id.full_name} - Since {punch.date_start} (Type: {punch.punch_type})")
    else:
        print("  No employees currently clocked in")

    # Show top 5 employees by total hours
    print('\n' + '=' * 80)
    print('Top 5 Employees by Total Hours (last 7 days):')
    print('=' * 80)

    from django.db.models import Sum
    emp_hours = EmployeePunch.objects.filter(
        date_end__isnull=False
    ).values('emp_id__emp_id', 'emp_id__emp_fname', 'emp_id__emp_lname').annotate(
        total_mins=Sum('mins_elapsed')
    ).order_by('-total_mins')[:5]

    for emp in emp_hours:
        total_hours = round(emp['total_mins'] / 60.0, 2)
        name = f"{emp['emp_id__emp_fname']} {emp['emp_id__emp_lname']}"
        print(f"  {name}: {total_hours} hours")

print('\n' + '=' * 80)
print('Test Complete!')
print('=' * 80)

"""
Full sync test - demonstrates all sync capabilities
Tests master data, transactional data, and employee punches
"""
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
from core.models import (
    Branch,
    Employee,
    EmployeePunch,
    Customer,
    ServiceOrder,
    ServiceOrderOperation,
    ServiceOrderItem,
)

print('=' * 80)
print('Django v3 Backend - Full Sync Demonstration')
print('=' * 80)

settings = Settings()
client = ExcedeClient(settings)
api_client = ExcedeAPIClient(client)
sync_service = ExcedeSyncService(api_client)

# ============================================================================
# 1. Master Data Sync
# ============================================================================

print('\n[STEP 1] Syncing Master Data...\n')

print('  Syncing branches...')
start = time.time()
branch_count = sync_service.sync_branches()
print(f'    OK {branch_count} branches in {time.time() - start:.2f}s')

print('  Syncing employees...')
start = time.time()
emp_count = sync_service.sync_employees()
print(f'    OK {emp_count} employees in {time.time() - start:.2f}s')

print('  Syncing customers...')
start = time.time()
cus_count = sync_service.sync_customers(where='')
print(f'    OK {cus_count} customers in {time.time() - start:.2f}s')

# ============================================================================
# 2. Service Orders (with children) - Branch 170, July 2025
# ============================================================================

print('\n[STEP 2] Syncing Service Orders with Operations and Items...\n')

where = 'BrnId eq "170" and DateInvoice ge DateTime(2025,7,1) and DateInvoice le DateTime(2025,7,31) and Estimate eq 0'
print(f'  Filter: Branch 170, July 2025, non-estimates')

start = time.time()
so_count = sync_service.sync_service_orders(where=where, include_children=True)
elapsed = time.time() - start

print(f'    OK {so_count} service orders in {elapsed:.2f}s')
print(f'    Performance: {so_count/elapsed:.1f} orders/second')

# ============================================================================
# 3. Employee Punches - Last 7 days
# ============================================================================

print('\n[STEP 3] Syncing Employee Time Punches...\n')

where_punches = 'DateStart ge DateTime(2026,3,11)'
print(f'  Filter: Punches since March 11, 2026')

start = time.time()
punch_count = sync_service.sync_employee_punches(where=where_punches)
elapsed = time.time() - start

print(f'    OK {punch_count} punches in {elapsed:.2f}s')

# ============================================================================
# 4. Database Summary
# ============================================================================

print('\n' + '=' * 80)
print('DATABASE SUMMARY')
print('=' * 80)

print('\nMaster Data:')
print(f'  Branches: {Branch.objects.count()}')
print(f'  Employees: {Employee.objects.count()}')
print(f'  Customers: {Customer.objects.count()}')

print('\nService Data:')
print(f'  Service Orders: {ServiceOrder.objects.count()}')
print(f'  Operations: {ServiceOrderOperation.objects.count()}')
print(f'  Items: {ServiceOrderItem.objects.count()}')

print('\nTime Tracking:')
print(f'  Employee Punches: {EmployeePunch.objects.count()}')
clocked_in = EmployeePunch.objects.filter(date_end__isnull=True).count()
print(f'  Currently Clocked In: {clocked_in}')

# ============================================================================
# 5. Sample Queries
# ============================================================================

print('\n' + '=' * 80)
print('SAMPLE QUERIES')
print('=' * 80)

# Top 5 service orders by revenue
print('\nTop 5 Service Orders by Total Revenue (July 2025):')
top_orders = ServiceOrder.objects.filter(
    date_invoice__month=7,
    date_invoice__year=2025
).order_by('-amt_subtotal')[:5]

for order in top_orders:
    print(f'  {order.id}: ${order.amt_subtotal:,.2f} - {order.brn_id.brn_name}')

# Operations per order
print('\nAverage Operations per Service Order:')
total_orders = ServiceOrder.objects.count()
total_ops = ServiceOrderOperation.objects.count()
if total_orders > 0:
    avg_ops = total_ops / total_orders
    print(f'  {avg_ops:.2f} operations per order')

# Items per order
print('\nAverage Items per Service Order:')
total_items = ServiceOrderItem.objects.count()
if total_orders > 0:
    avg_items = total_items / total_orders
    print(f'  {avg_items:.2f} items per order')

# Top technicians by hours (last 7 days)
print('\nTop 5 Technicians by Hours Worked (Last 7 Days):')
from django.db.models import Sum

tech_hours = EmployeePunch.objects.filter(
    date_end__isnull=False
).values(
    'emp_id__emp_fname', 'emp_id__emp_lname'
).annotate(
    total_mins=Sum('mins_elapsed')
).order_by('-total_mins')[:5]

for tech in tech_hours:
    total_hours = round(tech['total_mins'] / 60.0, 2)
    name = f"{tech['emp_id__emp_fname']} {tech['emp_id__emp_lname']}"
    print(f'  {name}: {total_hours} hours')

# Currently clocked in employees
print('\nCurrently Clocked In Employees:')
from django.db.models import Count
clocked_in_by_type = EmployeePunch.objects.filter(
    date_end__isnull=True
).values('punch_type').annotate(
    count=Count('id')
).order_by('-count')

for entry in clocked_in_by_type:
    print(f'  Type {entry["punch_type"]}: {entry["count"]} employees')

print('\n' + '=' * 80)
print('SYNC COMPLETE!')
print('=' * 80)
print('\nAll systems operational:')
print('  - Master data synced')
print('  - Service orders synced with operations and items')
print('  - Employee time punches synced')
print('  - Django admin ready at http://localhost:8000/admin')
print('\nNext steps:')
print('  - Set up automated sync with Celery')
print('  - Build REST API endpoints')
print('  - Create real-time dashboards')

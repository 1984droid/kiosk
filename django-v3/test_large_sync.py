"""Test optimized child syncing with larger dataset"""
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
from core.models import ServiceOrder, ServiceOrderOperation, ServiceOrderItem

# Clear existing test data
print("Clearing existing data...")
ServiceOrderItem.objects.all().delete()
ServiceOrderOperation.objects.all().delete()
ServiceOrder.objects.all().delete()

settings = Settings()
client = ExcedeClient(settings)
api_client = ExcedeAPIClient(client)
sync_service = ExcedeSyncService(api_client)

print('\n' + '=' * 80)
print('Testing OPTIMIZED sync WITH children (FULL MONTH)')
print('=' * 80)

# Sync 1 month of data for Branch 170
where = 'BrnId eq "170" and DateInvoice ge DateTime(2025,7,1) and DateInvoice le DateTime(2025,7,31) and Estimate eq 0'
print(f'\nWHERE: {where}')

start = time.time()
count = sync_service.sync_service_orders(where=where, include_children=True)
elapsed = time.time() - start

print(f'\n' + '=' * 80)
print(f'Synced {count} service orders WITH children in {elapsed:.2f} seconds')
print('=' * 80)

# Check DB
orders = ServiceOrder.objects.count()
ops = ServiceOrderOperation.objects.count()
items = ServiceOrderItem.objects.count()

print(f'\nDatabase totals:')
print(f'  Service Orders: {orders}')
print(f'  Operations: {ops}')
print(f'  Items: {items}')

if orders > 0:
    avg_ops = ops / orders
    avg_items = items / orders
    print(f'\nAverages per order:')
    print(f'  Operations: {avg_ops:.1f}')
    print(f'  Items: {avg_items:.1f}')

    print(f'\nPerformance metrics:')
    print(f'  Time per order: {elapsed/orders:.3f} seconds')
    print(f'  Orders per second: {orders/elapsed:.1f}')

"""Test parts orders and transfers sync"""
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
from core.models import PartsOrder, PartsOrderItem, PartsTransfer, PartsTransferItem

print('=' * 80)
print('Testing Parts Orders and Transfers Sync')
print('=' * 80)

settings = Settings()
client = ExcedeClient(settings)
api_client = ExcedeAPIClient(client)
sync_service = ExcedeSyncService(api_client)

# Test 1: Sync parts orders for July 2025, Branch 170
print('\n[Test 1] Syncing Parts Orders (Branch 170, July 2025)...')
where_parts = 'BrnId eq "170" and DateInvoice ge DateTime(2025,7,1) and DateInvoice le DateTime(2025,7,31)'
print(f'WHERE: {where_parts}\n')

start = time.time()
count = sync_service.sync_parts_orders(where=where_parts, include_items=True)
elapsed = time.time() - start

print(f'\nSynced {count} parts orders in {elapsed:.2f} seconds')

# Check database
total_orders = PartsOrder.objects.count()
total_items = PartsOrderItem.objects.count()

print(f'Total parts orders in database: {total_orders}')
print(f'Total parts order items: {total_items}')

if total_orders > 0:
    avg_items = total_items / total_orders
    print(f'Average items per order: {avg_items:.2f}')

# Test 2: Sync parts transfers
print('\n[Test 2] Syncing Parts Transfers (last 30 days)...')
where_transfers = 'DateCreate ge DateTime(2026,2,16)'
print(f'WHERE: {where_transfers}\n')

start = time.time()
count_trf = sync_service.sync_parts_transfers(where=where_transfers, include_items=True)
elapsed = time.time() - start

print(f'\nSynced {count_trf} parts transfers in {elapsed:.2f} seconds')

# Check database
total_transfers = PartsTransfer.objects.count()
total_trf_items = PartsTransferItem.objects.count()

print(f'Total parts transfers in database: {total_transfers}')
print(f'Total transfer items: {total_trf_items}')

if total_transfers > 0:
    avg_trf_items = total_trf_items / total_transfers
    print(f'Average items per transfer: {avg_trf_items:.2f}')

# Sample data
if total_orders > 0:
    print('\n' + '=' * 80)
    print('Sample Parts Orders:')
    print('=' * 80)

    sample_orders = PartsOrder.objects.order_by('-date_invoice')[:5]
    for order in sample_orders:
        items_count = PartsOrderItem.objects.filter(parts_order=order).count()
        print(f'\n  Order: {order.id}')
        print(f'  Branch: {order.brn_id.brn_name}')
        print(f'  Customer: {order.cus_id.cus_name if order.cus_id else "N/A"}')
        print(f'  Date: {order.date_invoice}')
        print(f'  Total: ${order.amt_total:,.2f}')
        print(f'  Items: {items_count}')

        # Show first 3 items
        items = PartsOrderItem.objects.filter(parts_order=order)[:3]
        if items:
            print(f'  Sample Items:')
            for item in items:
                print(f'    - {item.part_number}: {item.description} (Qty: {item.qty_sold}, Price: ${item.unit_price})')

if total_transfers > 0:
    print('\n' + '=' * 80)
    print('Sample Parts Transfers:')
    print('=' * 80)

    sample_transfers = PartsTransfer.objects.order_by('-date_created')[:5]
    for transfer in sample_transfers:
        items_count = PartsTransferItem.objects.filter(transfer=transfer).count()
        print(f'\n  Transfer: {transfer.id}')
        print(f'  From: {transfer.from_brn_id.brn_name}')
        print(f'  To: {transfer.to_brn_id.brn_name}')
        print(f'  Date: {transfer.date_created}')
        print(f'  Total Cost: ${transfer.total_cost:,.2f}')
        print(f'  Items: {items_count}')

        # Show first 3 items
        items = PartsTransferItem.objects.filter(transfer=transfer)[:3]
        if items:
            print(f'  Sample Items:')
            for item in items:
                print(f'    - {item.part_number}: Qty {item.qty_transferred}, Cost: ${item.unit_cost}')

print('\n' + '=' * 80)
print('Test Complete!')
print('=' * 80)

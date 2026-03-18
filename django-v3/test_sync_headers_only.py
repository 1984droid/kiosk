"""Quick test of syncing service order headers only"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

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

settings = Settings()
client = ExcedeClient(settings)
api_client = ExcedeAPIClient(client)
sync_service = ExcedeSyncService(api_client)

print('Testing sync WITHOUT children (headers only)...')
where = 'BrnId eq "170" and DateInvoice ge DateTime(2025,7,1) and Estimate eq 0'
print(f'WHERE: {where}')

count = sync_service.sync_service_orders(where=where, include_children=False)
print(f'\nSynced {count} service orders (headers only)')

# Check DB
from core.models import ServiceOrder
total = ServiceOrder.objects.count()
branch_170 = ServiceOrder.objects.filter(brn_id="170").count()
print(f'\nDatabase check:')
print(f'  Total: {total}')
print(f'  Branch 170: {branch_170}')

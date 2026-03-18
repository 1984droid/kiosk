"""
Django management command to sync data from Excede API
Usage: python manage.py sync_excede_data [options]
"""

import logging
from datetime import datetime, timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone

import sys
from pathlib import Path

# Add parent directory to import excede_sdk
parent_dir = Path(__file__).resolve().parent.parent.parent.parent.parent
sys.path.insert(0, str(parent_dir))

from excede_sdk.client import ExcedeClient
from excede_sdk.config import Settings

from core.services.excede_client import ExcedeAPIClient
from core.services.excede_sync import ExcedeSyncService

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = "Sync data from Excede API to Django database"

    def add_arguments(self, parser):
        parser.add_argument(
            "--full",
            action="store_true",
            help="Full sync (all data, no date filter)",
        )
        parser.add_argument(
            "--master-only",
            action="store_true",
            help="Sync only master data (branches, employees, customers)",
        )
        parser.add_argument(
            "--service-orders",
            action="store_true",
            help="Sync service orders only",
        )
        parser.add_argument(
            "--parts-orders",
            action="store_true",
            help="Sync parts orders only (Branch 180)",
        )
        parser.add_argument(
            "--parts-transfers",
            action="store_true",
            help="Sync parts transfers only",
        )
        parser.add_argument(
            "--days-back",
            type=int,
            default=7,
            help="Number of days back to sync (default: 7)",
        )
        parser.add_argument(
            "--branch",
            type=str,
            help="Sync specific branch only (e.g., '120')",
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("=" * 80))
        self.stdout.write(self.style.SUCCESS("Excede Data Sync Started"))
        self.stdout.write(self.style.SUCCESS("=" * 80))

        # Initialize Excede client
        try:
            settings = Settings()
            excede_client = ExcedeClient(settings)
            api_client = ExcedeAPIClient(excede_client)
            sync_service = ExcedeSyncService(api_client)
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Failed to initialize Excede client: {e}"))
            return

        # Determine sync strategy
        full_sync = options["full"]
        master_only = options["master_only"]
        service_orders_only = options["service_orders"]
        parts_orders_only = options["parts_orders"]
        parts_transfers_only = options["parts_transfers"]
        days_back = options["days_back"]
        branch_filter = options["branch"]

        # Build date filter for incremental sync (Excede OData format)
        if not full_sync and not master_only:
            cutoff_date = timezone.now() - timedelta(days=days_back)
            date_filter = f"DateInvoice ge DateTime({cutoff_date.year},{cutoff_date.month},{cutoff_date.day})"
            self.stdout.write(f"Using date filter: {date_filter}")
        else:
            date_filter = ""

        # Build branch filter
        branch_where = ""
        if branch_filter:
            branch_where = f'BrnId eq "{branch_filter}"'
            self.stdout.write(f"Filtering by branch: {branch_filter}")

        try:
            # STEP 1: Master Data (always sync first for foreign keys)
            if not service_orders_only and not parts_orders_only and not parts_transfers_only:
                self.stdout.write("\n" + "=" * 80)
                self.stdout.write(self.style.WARNING("STEP 1: Syncing Master Data"))
                self.stdout.write("=" * 80)

                # Branches
                self.stdout.write("\n[1/3] Syncing Branches...")
                count = sync_service.sync_branches(where=branch_where)
                self.stdout.write(self.style.SUCCESS(f"OK Synced {count} branches"))

                # Employees
                self.stdout.write("\n[2/3] Syncing Employees...")
                count = sync_service.sync_employees(where=branch_where)
                self.stdout.write(self.style.SUCCESS(f"OK Synced {count} employees"))

                # Customers
                self.stdout.write("\n[3/3] Syncing Customers...")
                count = sync_service.sync_customers()
                self.stdout.write(self.style.SUCCESS(f"OK Synced {count} customers"))

            if master_only:
                self.stdout.write("\n" + "=" * 80)
                self.stdout.write(self.style.SUCCESS("Master data sync complete!"))
                self.stdout.write("=" * 80)
                return

            # STEP 2: Service Orders
            if not parts_orders_only and not parts_transfers_only:
                self.stdout.write("\n" + "=" * 80)
                self.stdout.write(self.style.WARNING("STEP 2: Syncing Service Orders"))
                self.stdout.write("=" * 80)

                # Build WHERE clause
                where_clauses = []
                if date_filter:
                    where_clauses.append(date_filter)
                if branch_where:
                    where_clauses.append(branch_where)
                # Exclude estimates
                where_clauses.append("Estimate eq 0")

                where = " and ".join(where_clauses) if where_clauses else ""

                self.stdout.write(f"\nSyncing service orders with WHERE: {where}")
                count = sync_service.sync_service_orders(where=where, include_children=True)
                self.stdout.write(self.style.SUCCESS(f"OK Synced {count} service orders (with operations & items)"))

            # STEP 3: Parts Orders (Branch 180)
            if not service_orders_only and not parts_transfers_only:
                self.stdout.write("\n" + "=" * 80)
                self.stdout.write(self.style.WARNING("STEP 3: Syncing Parts Orders (Branch 180)"))
                self.stdout.write("=" * 80)

                # Build WHERE clause
                where_clauses = []
                if date_filter:
                    where_clauses.append(date_filter)
                if branch_filter:
                    where_clauses.append(f'BrnId eq "{branch_filter}"')
                else:
                    # Default to Branch 180 if not specified
                    where_clauses.append('BrnId eq "180"')

                where = " and ".join(where_clauses) if where_clauses else ""

                self.stdout.write(f"\nSyncing parts orders with WHERE: {where}")
                count = sync_service.sync_parts_orders(where=where, include_items=True)
                self.stdout.write(self.style.SUCCESS(f"OK Synced {count} parts orders (with items)"))

            # STEP 4: Parts Transfers (Branch 180 support metrics)
            if not service_orders_only and not parts_orders_only:
                self.stdout.write("\n" + "=" * 80)
                self.stdout.write(self.style.WARNING("STEP 4: Syncing Parts Transfers"))
                self.stdout.write("=" * 80)

                # Build WHERE clause (transfers are usually less time-sensitive)
                where_clauses = []
                if not full_sync:
                    # Last 30 days for transfers
                    cutoff = timezone.now() - timedelta(days=30)
                    where_clauses.append(f"DateCreate ge DateTime({cutoff.year},{cutoff.month},{cutoff.day})")

                if branch_filter:
                    # Transfers FROM or TO this branch
                    where_clauses.append(f"(BrnIdFrom eq '{branch_filter}' or BrnIdTo eq '{branch_filter}')")

                where = " and ".join(where_clauses) if where_clauses else ""

                self.stdout.write(f"\nSyncing parts transfers with WHERE: {where}")
                count = sync_service.sync_parts_transfers(where=where, include_items=True)
                self.stdout.write(self.style.SUCCESS(f"OK Synced {count} parts transfers (with items)"))

            # Success summary
            self.stdout.write("\n" + "=" * 80)
            self.stdout.write(self.style.SUCCESS("OK Excede Data Sync Complete!"))
            self.stdout.write("=" * 80)

        except Exception as e:
            self.stdout.write("\n" + "=" * 80)
            self.stdout.write(self.style.ERROR(f"FAIL Sync failed with error: {e}"))
            self.stdout.write("=" * 80)
            logger.exception("Sync failed")
            raise

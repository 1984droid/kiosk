# app/services/sales_report_workflow_service.py
"""
Complete workflow service for daily sales report generation.
Handles CSV generation, OneDrive upload, and Excel refresh.
"""
from __future__ import annotations

import json
import logging
import shutil
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

from app.services.sales_report_service import SalesReportService
from app.schemas.sales_report import SalesReportRequest

logger = logging.getLogger(__name__)


class SalesReportWorkflowService:
    """Service for complete sales report workflow."""

    def __init__(self, sales_service: SalesReportService, config_path: Optional[Path] = None):
        self._sales_service = sales_service
        self._config_path = config_path or Path("config/daily_sales_report.json")
        self._config = self._load_config()

    def _load_config(self) -> dict:
        """Load configuration from JSON file."""
        if not self._config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self._config_path}")

        with open(self._config_path, 'r') as f:
            return json.load(f)

    def run_daily_workflow(
        self,
        target_date: Optional[datetime] = None,
        use_yesterday: bool = True,
        start_date_override: Optional[datetime] = None,
        end_date_override: Optional[datetime] = None
    ) -> dict:
        """
        Run complete daily sales report workflow.

        Steps:
        1. Generate CSV reports for target date or date range
        2. Upload CSVs to OneDrive
        3. Download Excel workbook from OneDrive
        4. Refresh Excel data connections
        5. Upload refreshed Excel back to OneDrive

        Args:
            target_date: Date to generate report for (default: yesterday)
            use_yesterday: If True, use yesterday's data
            start_date_override: Override start date (for custom date ranges)
            end_date_override: Override end date (for custom date ranges)

        Returns:
            dict with workflow results and status
        """
        start_time = datetime.now()
        logger.info(f"Starting daily sales report workflow at {start_time}")

        try:
            # Step 1: Determine date range
            if start_date_override and end_date_override:
                # Use custom date range
                start_date = start_date_override.replace(hour=0, minute=0, second=0, microsecond=0)
                end_date = end_date_override.replace(hour=23, minute=59, second=59, microsecond=0)
            elif target_date is None:
                if use_yesterday:
                    target_date = datetime.now() - timedelta(days=1)
                else:
                    target_date = datetime.now()
                start_date = target_date.replace(hour=0, minute=0, second=0, microsecond=0)
                end_date = target_date.replace(hour=23, minute=59, second=59, microsecond=0)
            else:
                start_date = target_date.replace(hour=0, minute=0, second=0, microsecond=0)
                end_date = target_date.replace(hour=23, minute=59, second=59, microsecond=0)

            logger.info(f"Generating report for: {start_date.date()} to {end_date.date()}")

            # Step 2: Generate CSV reports
            logger.info("Step 1/5: Generating CSV reports...")
            csv_results = self._generate_csv_reports(start_date, end_date)

            # Step 3: Upload to OneDrive
            logger.info("Step 2/2: Uploading CSVs to OneDrive...")
            upload_results = self._upload_to_onedrive(csv_results)

            # Excel refresh is handled by a separate scheduled task at 6:45 AM
            logger.info("CSV upload complete. Excel refresh will be handled by scheduled task.")

            duration = (datetime.now() - start_time).total_seconds()
            logger.info(f"Workflow completed successfully in {duration:.1f} seconds")

            return {
                "success": True,
                "duration_seconds": duration,
                "target_date": target_date.isoformat() if target_date else None,
                "csv_reports": csv_results,
                "upload_results": upload_results,
                "excel_refresh": "Skipped - handled by separate scheduled task",
            }

        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            logger.error(f"Workflow failed after {duration:.1f} seconds: {e}", exc_info=True)
            return {
                "success": False,
                "duration_seconds": duration,
                "error": str(e),
                "error_type": type(e).__name__,
            }

    def _generate_csv_reports(self, start_date: datetime, end_date: datetime) -> dict:
        """Generate both salesman and customer CSV reports."""
        request = SalesReportRequest(
            start_date=start_date,
            end_date=end_date,
            branch_201=self._config.get("branch_201", "201"),
            roles=self._config.get("roles", [612, 620, 626, 631]),
            posted_only=True,
            use_pending=False,  # Don't use pending, we'll handle files directly
            auto_promote=False,
        )

        # Generate salesman report
        logger.info("Generating salesman report...")
        salesman_rows = self._sales_service.generate_sales_by_salesman(request)

        output_dir = Path("reports/sales_workflow")
        output_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        salesman_path = output_dir / f"salesman_{timestamp}.csv"

        salesman_file = self._sales_service.export_to_csv(
            rows=salesman_rows,
            output_path=salesman_path,
            use_pending=False,
            facts_only=True
        )

        # Generate customer report
        logger.info("Generating customer report...")
        customer_rows = self._sales_service.generate_sales_by_customer(request)

        customer_path = output_dir / f"customer_{timestamp}.csv"

        customer_file = self._sales_service.export_customer_to_csv(
            rows=customer_rows,
            output_path=customer_path,
            use_pending=False,
        )

        return {
            "salesman": {
                "path": str(salesman_file),
                "rows": len(salesman_rows),
                "employees": len(set(r.emp_id for r in salesman_rows)),
            },
            "customer": {
                "path": str(customer_file),
                "rows": len(customer_rows),
                "employees": len(set(r.emp_id for r in customer_rows)),
                "customers": len(set(r.bill_cus_id for r in customer_rows)),
            }
        }

    def _upload_to_onedrive(self, csv_results: dict) -> dict:
        """Upload CSV files to OneDrive folder."""
        onedrive_folder = Path(self._config["onedrive_csv_folder"])

        if not onedrive_folder.exists():
            logger.warning(f"OneDrive folder doesn't exist, creating: {onedrive_folder}")
            onedrive_folder.mkdir(parents=True, exist_ok=True)

        results = {}

        # Upload salesman CSV
        salesman_source = Path(csv_results["salesman"]["path"])
        salesman_target = onedrive_folder / self._config["salesman_csv_name"]

        logger.info(f"Copying salesman CSV: {salesman_source} -> {salesman_target}")
        shutil.copy2(salesman_source, salesman_target)
        results["salesman"] = str(salesman_target)

        # Upload customer CSV
        customer_source = Path(csv_results["customer"]["path"])
        customer_target = onedrive_folder / self._config["customer_csv_name"]

        logger.info(f"Copying customer CSV: {customer_source} -> {customer_target}")
        shutil.copy2(customer_source, customer_target)
        results["customer"] = str(customer_target)

        # Wait for OneDrive sync (basic check)
        time.sleep(2)

        return results

    def _download_excel(self) -> Path:
        """Download Excel workbook from OneDrive to temp folder."""
        import subprocess

        excel_source = Path(self._config["onedrive_excel_file"])

        if not excel_source.exists():
            raise FileNotFoundError(f"Excel file not found in OneDrive: {excel_source}")

        temp_folder = Path(self._config["local_temp_folder"])
        temp_folder.mkdir(parents=True, exist_ok=True)

        # Use unique temp filename to avoid any conflicts
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        excel_temp = temp_folder / f"SalesRepository_temp_{timestamp}.xlsx"

        logger.info(f"Copying Excel: {excel_source} -> {excel_temp}")
        shutil.copy2(excel_source, excel_temp)

        # Remove read-only attribute using Windows attrib command
        try:
            subprocess.run(['attrib', '-R', str(excel_temp)], capture_output=True, check=True)
            logger.info("Removed read-only attribute from temp file")
        except Exception as e:
            logger.warning(f"Could not change file attributes: {e}")

        # Wait for file system and OneDrive to release locks
        logger.info("Waiting for file locks to release...")
        time.sleep(5)

        return excel_temp

    def _refresh_excel(self, excel_path: Path) -> dict:
        """Refresh Excel data connections using COM automation."""
        try:
            import win32com.client
            import pythoncom
        except ImportError:
            raise ImportError("pywin32 is required for Excel automation. Install with: pip install pywin32")

        logger.info(f"Opening Excel: {excel_path}")

        # Verify file exists and is accessible
        if not excel_path.exists():
            raise FileNotFoundError(f"Excel file does not exist: {excel_path}")

        logger.info(f"File size: {excel_path.stat().st_size} bytes")

        # Initialize COM
        pythoncom.CoInitialize()

        # Kill any existing Excel processes that might be locking files
        try:
            import subprocess
            logger.info("Checking for existing Excel processes...")
            result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq EXCEL.EXE'],
                                  capture_output=True, text=True, timeout=5)
            if 'EXCEL.EXE' in result.stdout:
                logger.warning("Excel is already running. This may cause file locking issues.")
        except Exception as e:
            logger.debug(f"Could not check for Excel processes: {e}")

        excel = None
        workbook = None

        try:
            # Create Excel COM object
            logger.info("Creating Excel COM object...")
            excel = win32com.client.DispatchEx("Excel.Application")
            excel.Visible = False
            excel.DisplayAlerts = False
            excel.AskToUpdateLinks = False

            # Ensure COM is properly initialized
            excel.ScreenUpdating = False

            # Open workbook with absolute path - use raw Windows path
            abs_path = str(excel_path.absolute()).replace('/', '\\')
            logger.info(f"Opening workbook at: {abs_path}")

            # Retry opening the file in case OneDrive is syncing
            max_retries = 5
            retry_delay = 2
            workbook = None

            for attempt in range(1, max_retries + 1):
                try:
                    # Open with parameters to prevent update prompts
                    workbook = excel.Workbooks.Open(
                        abs_path,
                        UpdateLinks=0,  # Don't update links
                        ReadOnly=False,
                        IgnoreReadOnlyRecommended=True,
                        Notify=False
                    )
                    logger.info(f"Successfully opened workbook on attempt {attempt}")
                    break
                except Exception as e:
                    if attempt < max_retries:
                        logger.warning(f"Failed to open workbook (attempt {attempt}/{max_retries}): {e}")
                        logger.info(f"Waiting {retry_delay} seconds before retry...")
                        time.sleep(retry_delay)
                    else:
                        logger.error(f"Failed to open workbook after {max_retries} attempts")
                        raise

            if not workbook:
                raise Exception("Failed to open workbook after retries")

            logger.info(f"Workbook opened. Sheets: {workbook.Sheets.Count}")

            # Count connections
            connection_count = workbook.Connections.Count
            logger.info(f"Found {connection_count} data connections")

            if connection_count == 0:
                logger.warning("No data connections found in workbook!")
            else:
                # List all connections
                for i in range(1, connection_count + 1):
                    conn = workbook.Connections(i)
                    logger.info(f"  Connection {i}: {conn.Name} (Type: {conn.Type})")

            # Refresh all data connections
            logger.info("Refreshing all data connections...")
            workbook.RefreshAll()

            # Wait for refresh to complete with timeout
            logger.info("Waiting for refresh to complete...")
            max_wait = 300  # 5 minutes
            wait_interval = 2  # 2 seconds
            elapsed = 0

            while elapsed < max_wait:
                try:
                    excel.CalculateUntilAsyncQueriesDone()
                    break
                except Exception as e:
                    logger.debug(f"Still waiting for async queries... {elapsed}s elapsed")
                    time.sleep(wait_interval)
                    elapsed += wait_interval

            if elapsed >= max_wait:
                logger.warning("Refresh timeout reached, but continuing with save...")

            # Additional wait for background refresh
            time.sleep(3)

            # Save
            logger.info("Saving workbook...")
            workbook.Save()
            logger.info("Workbook saved successfully")

            return {
                "success": True,
                "path": str(excel_path),
                "connections": connection_count,
            }

        except Exception as e:
            logger.error(f"Error during Excel refresh: {e}", exc_info=True)
            raise

        finally:
            # Cleanup COM objects
            try:
                if workbook:
                    logger.info("Closing workbook...")
                    workbook.Close(SaveChanges=False)
            except Exception as e:
                logger.warning(f"Error closing workbook: {e}")

            try:
                if excel:
                    logger.info("Quitting Excel...")
                    excel.Quit()
            except Exception as e:
                logger.warning(f"Error quitting Excel: {e}")

            # Release COM references
            try:
                if workbook:
                    del workbook
                if excel:
                    del excel
            except Exception as e:
                logger.warning(f"Error releasing COM objects: {e}")

            # Uninitialize COM
            try:
                pythoncom.CoUninitialize()
            except Exception as e:
                logger.warning(f"Error uninitializing COM: {e}")

    def _upload_excel(self, excel_temp_path: Path) -> dict:
        """
        Upload refreshed Excel workbook back to OneDrive.

        Retries with exponential backoff if file is locked by OneDrive sync.
        """
        excel_target = Path(self._config["onedrive_excel_file"])

        logger.info(f"Copying refreshed Excel: {excel_temp_path} -> {excel_target}")

        # Retry settings
        max_retries = 10
        initial_delay = 5  # seconds
        max_delay = 300  # 5 minutes

        for attempt in range(1, max_retries + 1):
            try:
                shutil.copy2(excel_temp_path, excel_target)

                # Wait for OneDrive sync
                time.sleep(2)

                logger.info(f"Successfully uploaded Excel on attempt {attempt}")

                return {
                    "success": True,
                    "path": str(excel_target),
                    "size": excel_target.stat().st_size,
                    "attempts": attempt,
                }

            except PermissionError as e:
                # Calculate exponential backoff delay
                delay = min(initial_delay * (2 ** (attempt - 1)), max_delay)

                if attempt < max_retries:
                    logger.warning(
                        f"Excel file is locked (attempt {attempt}/{max_retries}). "
                        f"Retrying in {delay} seconds... Error: {e}"
                    )
                    time.sleep(delay)
                else:
                    logger.error(f"Failed to upload Excel after {max_retries} attempts")
                    raise Exception(
                        f"Failed to upload Excel file after {max_retries} attempts. "
                        f"File may be open in Excel or locked by OneDrive sync. "
                        f"Please close the file and try again."
                    )

            except Exception as e:
                # Other errors should fail immediately
                logger.error(f"Unexpected error uploading Excel: {e}")
                raise

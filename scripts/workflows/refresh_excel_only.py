"""
Standalone script to refresh Excel workbook data connections.
Designed to run as a scheduled task with retries.
"""
import sys
import json
import time
import logging
from pathlib import Path
from datetime import datetime

# Setup logging
log_dir = Path(__file__).parent.parent / "temp"
log_dir.mkdir(parents=True, exist_ok=True)
log_file = log_dir / f"excel_refresh_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def kill_excel_processes():
    """Kill any existing Excel processes."""
    import subprocess
    try:
        logger.info("Checking for running Excel processes...")
        result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq EXCEL.EXE'],
                              capture_output=True, text=True, timeout=5)

        if 'EXCEL.EXE' in result.stdout:
            logger.warning("Excel is running. Attempting to close it...")
            subprocess.run(['taskkill', '/F', '/IM', 'EXCEL.EXE'],
                         capture_output=True, timeout=10)
            logger.info("Excel processes terminated")
            time.sleep(3)  # Wait for processes to fully close
            return True
        else:
            logger.info("No Excel processes found")
            return False
    except Exception as e:
        logger.warning(f"Could not check/kill Excel processes: {e}")
        return False


def refresh_excel_file(excel_path: Path, max_retries: int = 10, retry_delay: int = 30):
    """
    Refresh Excel file with retries.

    Args:
        excel_path: Path to Excel file
        max_retries: Maximum number of retry attempts
        retry_delay: Seconds to wait between retries

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        import win32com.client
        import pythoncom
    except ImportError:
        logger.error("pywin32 is not installed. Install with: pip install pywin32")
        return False

    if not excel_path.exists():
        logger.error(f"Excel file not found: {excel_path}")
        return False

    logger.info(f"Excel file: {excel_path}")
    logger.info(f"File size: {excel_path.stat().st_size} bytes")

    for attempt in range(1, max_retries + 1):
        logger.info(f"=" * 60)
        logger.info(f"Attempt {attempt}/{max_retries}")
        logger.info(f"=" * 60)

        # Kill Excel before each attempt
        kill_excel_processes()
        time.sleep(2)

        excel = None
        workbook = None

        try:
            # Initialize COM
            pythoncom.CoInitialize()

            logger.info("Creating Excel COM object...")
            excel = win32com.client.DispatchEx("Excel.Application")
            excel.Visible = False
            excel.DisplayAlerts = False
            excel.AskToUpdateLinks = False
            excel.ScreenUpdating = False

            abs_path = str(excel_path.absolute()).replace('/', '\\')
            logger.info(f"Opening workbook: {abs_path}")

            # Try to open the workbook
            workbook = excel.Workbooks.Open(
                abs_path,
                UpdateLinks=0,
                ReadOnly=False,
                IgnoreReadOnlyRecommended=True,
                Notify=False
            )

            logger.info(f"Workbook opened successfully!")
            logger.info(f"  Sheets: {workbook.Sheets.Count}")

            # Check data connections
            try:
                connection_count = workbook.Connections.Count
                logger.info(f"  Data connections: {connection_count}")

                if connection_count > 0:
                    for i in range(1, connection_count + 1):
                        conn = workbook.Connections(i)
                        logger.info(f"    {i}. {conn.Name}")
            except Exception as e:
                logger.warning(f"Could not enumerate connections: {e}")

            # Refresh all data connections
            logger.info("Refreshing all data connections...")
            workbook.RefreshAll()

            # Wait for refresh to complete
            logger.info("Waiting for refresh to complete...")
            max_wait = 300  # 5 minutes
            wait_interval = 2
            elapsed = 0

            while elapsed < max_wait:
                try:
                    excel.CalculateUntilAsyncQueriesDone()
                    logger.info("Refresh completed!")
                    break
                except:
                    time.sleep(wait_interval)
                    elapsed += wait_interval
                    if elapsed % 10 == 0:
                        logger.info(f"  Still waiting... {elapsed}s elapsed")

            if elapsed >= max_wait:
                logger.warning("Refresh timeout reached, but continuing with save...")

            # Additional wait for background operations
            time.sleep(3)

            # Save the workbook
            logger.info("Saving workbook...")
            workbook.Save()
            logger.info("Workbook saved successfully!")

            # Close workbook
            logger.info("Closing workbook...")
            workbook.Close(SaveChanges=False)
            workbook = None

            # Quit Excel
            logger.info("Quitting Excel...")
            excel.Quit()
            excel = None

            logger.info("=" * 60)
            logger.info("SUCCESS! Excel refresh completed successfully")
            logger.info("=" * 60)

            return True

        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {e}")

            # Cleanup on error
            try:
                if workbook:
                    logger.info("Closing workbook after error...")
                    workbook.Close(SaveChanges=False)
            except:
                pass

            try:
                if excel:
                    logger.info("Quitting Excel after error...")
                    excel.Quit()
            except:
                pass

            try:
                if workbook:
                    del workbook
                if excel:
                    del excel
            except:
                pass

            try:
                pythoncom.CoUninitialize()
            except:
                pass

            # Kill any hung Excel processes
            kill_excel_processes()

            if attempt < max_retries:
                logger.info(f"Waiting {retry_delay} seconds before retry...")
                time.sleep(retry_delay)
            else:
                logger.error(f"All {max_retries} attempts failed")
                return False

        finally:
            # Final cleanup
            try:
                pythoncom.CoUninitialize()
            except:
                pass

    return False


def main():
    """Main entry point."""
    logger.info("=" * 80)
    logger.info("Excel Refresh Utility")
    logger.info(f"Started at: {datetime.now()}")
    logger.info("=" * 80)

    # Load config
    config_path = Path(__file__).parent.parent / "config" / "daily_sales_report.json"

    if not config_path.exists():
        logger.error(f"Config file not found: {config_path}")
        return 1

    try:
        with open(config_path) as f:
            config = json.load(f)
    except Exception as e:
        logger.error(f"Failed to load config: {e}")
        return 1

    excel_path = Path(config["onedrive_excel_file"])

    if not excel_path.exists():
        logger.error(f"Excel file not found: {excel_path}")
        return 1

    # Run refresh with retries
    success = refresh_excel_file(
        excel_path=excel_path,
        max_retries=10,
        retry_delay=30  # 30 seconds between retries
    )

    logger.info("=" * 80)
    if success:
        logger.info("RESULT: Excel refresh completed successfully! ✓")
        logger.info(f"Log file: {log_file}")
        return 0
    else:
        logger.error("RESULT: Excel refresh failed after all retries ✗")
        logger.info(f"Log file: {log_file}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

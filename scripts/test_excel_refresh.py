"""
Test script to diagnose Excel refresh issues
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import logging
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_excel_refresh():
    """Test Excel refresh functionality"""

    # Test 1: Check if pywin32 is installed
    logger.info("=" * 60)
    logger.info("TEST 1: Checking pywin32 installation")
    logger.info("=" * 60)

    try:
        import win32com.client
        import pythoncom
        logger.info("✓ pywin32 is installed")
    except ImportError as e:
        logger.error(f"✗ pywin32 is NOT installed: {e}")
        logger.error("Install with: pip install pywin32")
        return False

    # Test 2: Check if Excel is available
    logger.info("")
    logger.info("=" * 60)
    logger.info("TEST 2: Checking Excel COM availability")
    logger.info("=" * 60)

    excel = None
    try:
        pythoncom.CoInitialize()
        excel = win32com.client.DispatchEx("Excel.Application")
        logger.info(f"✓ Excel is available: {excel.Version}")
        excel.Quit()
        del excel
        pythoncom.CoUninitialize()
    except Exception as e:
        logger.error(f"✗ Cannot create Excel COM object: {e}")
        return False

    # Test 3: Check config file
    logger.info("")
    logger.info("=" * 60)
    logger.info("TEST 3: Checking configuration")
    logger.info("=" * 60)

    import json
    config_path = Path(__file__).parent.parent / "config" / "daily_sales_report.json"

    if not config_path.exists():
        logger.error(f"✗ Config file not found: {config_path}")
        return False

    logger.info(f"✓ Config file found: {config_path}")

    with open(config_path) as f:
        config = json.load(f)

    excel_file = Path(config["onedrive_excel_file"])
    logger.info(f"Excel file path: {excel_file}")

    if not excel_file.exists():
        logger.error(f"✗ Excel file not found: {excel_file}")
        return False

    logger.info(f"✓ Excel file exists: {excel_file.stat().st_size} bytes")

    # Test 4: Try to open the Excel file
    logger.info("")
    logger.info("=" * 60)
    logger.info("TEST 4: Opening Excel workbook")
    logger.info("=" * 60)

    excel = None
    workbook = None

    try:
        pythoncom.CoInitialize()

        logger.info("Creating Excel application...")
        excel = win32com.client.DispatchEx("Excel.Application")
        excel.Visible = False
        excel.DisplayAlerts = False

        abs_path = str(excel_file.absolute()).replace('/', '\\')
        logger.info(f"Opening workbook: {abs_path}")

        workbook = excel.Workbooks.Open(
            abs_path,
            UpdateLinks=0,
            ReadOnly=True,  # Open read-only for testing
            IgnoreReadOnlyRecommended=True
        )

        logger.info(f"✓ Workbook opened successfully")
        logger.info(f"  Sheets: {workbook.Sheets.Count}")

        # Check connections
        try:
            connection_count = workbook.Connections.Count
            logger.info(f"  Connections: {connection_count}")

            if connection_count > 0:
                logger.info("  Connection details:")
                for i in range(1, connection_count + 1):
                    conn = workbook.Connections(i)
                    logger.info(f"    {i}. {conn.Name} (Type: {conn.Type})")
            else:
                logger.warning("  ⚠ No data connections found!")
        except Exception as e:
            logger.warning(f"  Could not read connections: {e}")

        logger.info("✓ All tests passed!")
        return True

    except Exception as e:
        logger.error(f"✗ Error opening workbook: {e}", exc_info=True)
        return False

    finally:
        try:
            if workbook:
                workbook.Close(SaveChanges=False)
            if excel:
                excel.Quit()
            if workbook:
                del workbook
            if excel:
                del excel
            pythoncom.CoUninitialize()
        except Exception as e:
            logger.warning(f"Error during cleanup: {e}")

if __name__ == "__main__":
    logger.info("Excel Refresh Diagnostic Tool")
    logger.info(f"Time: {datetime.now()}")
    logger.info("")

    success = test_excel_refresh()

    logger.info("")
    logger.info("=" * 60)
    if success:
        logger.info("RESULT: All tests passed! ✓")
        logger.info("The Excel refresh should work correctly.")
    else:
        logger.info("RESULT: Tests failed! ✗")
        logger.info("Please fix the issues above before running the workflow.")
    logger.info("=" * 60)

    sys.exit(0 if success else 1)

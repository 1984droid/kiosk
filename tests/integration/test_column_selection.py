"""
Test script to determine the correct syntax for column/field selection in Excede API.

This script tests multiple variations of OData $select syntax to find what works.
"""

import sys
import json
import logging
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, 'C:\\NextGenProjects\\ExcedeBackend')

from excede_sdk.client import ExcedeClient
from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria
from excede_sdk.config import Settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_response_size(result) -> int:
    """Calculate approximate size of response in bytes"""
    if not result:
        return 0
    try:
        json_str = json.dumps(result.to_dict() if hasattr(result, 'to_dict') else str(result))
        return len(json_str.encode('utf-8'))
    except:
        return len(str(result).encode('utf-8'))


def test_vehicle_search():
    """Test various column selection syntaxes on VHVIN table"""

    settings = Settings()
    client = ExcedeClient(settings=settings)

    # Find a vehicle to test with
    logger.info("=" * 80)
    logger.info("FINDING TEST VEHICLE...")
    logger.info("=" * 80)

    base_criteria = DbSearchCriteria(
        where="",
        limit=1,
    )

    baseline_result = client.dispatch(
        "excede_sdk.excede_api_client.api.vehicle.post_api_search_vehicle",
        body=base_criteria,
    )

    if not baseline_result or not baseline_result.items:
        logger.error("No vehicles found in database!")
        return

    test_vehicle = baseline_result.items[0]
    test_id = test_vehicle.id
    baseline_size = get_response_size(baseline_result)

    logger.info(f"✓ Found test vehicle: {test_id}")
    logger.info(f"✓ Baseline response size: {baseline_size:,} bytes")
    logger.info(f"✓ Baseline has {len(dir(test_vehicle))} attributes")

    # Test configurations
    test_cases = [
        # ===== TEST 1: includes as column list (OData $select equivalent) =====
        {
            "name": "includes=['Id', 'Vin', 'Make', 'Model']",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=["Id", "Vin", "Make", "Model"],
                limit=1,
            ),
        },

        # ===== TEST 2: includes with lowercase =====
        {
            "name": "includes=['id', 'vin', 'make', 'model']",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=["id", "vin", "make", "model"],
                limit=1,
            ),
        },

        # ===== TEST 3: includes with snake_case =====
        {
            "name": "includes=['id', 'vin', 'make', 'model', 'model_year']",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=["id", "vin", "make", "model", "model_year"],
                limit=1,
            ),
        },

        # ===== TEST 4: includes with camelCase =====
        {
            "name": "includes=['Id', 'Vin', 'Make', 'Model', 'ModelYear']",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=["Id", "Vin", "Make", "Model", "ModelYear"],
                limit=1,
            ),
        },

        # ===== TEST 5: where clause with $select =====
        {
            "name": "where with '$select=Id,Vin,Make,Model'",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                order_by="$select=Id,Vin,Make,Model",
                limit=1,
            ),
        },

        # ===== TEST 6: includes as comma-separated string =====
        {
            "name": "includes=['Id,Vin,Make,Model'] (single string)",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=["Id,Vin,Make,Model"],
                limit=1,
            ),
        },

        # ===== TEST 7: where clause appended with $select =====
        {
            "name": "where='Id eq X&$select=Id,Vin,Make,Model'",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"&$select=Id,Vin,Make,Model',
                limit=1,
            ),
        },

        # ===== TEST 8: order_by with select =====
        {
            "name": "order_by='Id&$select=Id,Vin,Make,Model'",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                order_by="Id&$select=Id,Vin,Make,Model",
                limit=1,
            ),
        },

        # ===== TEST 9: Just Id field =====
        {
            "name": "includes=['Id'] (single field)",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=["Id"],
                limit=1,
            ),
        },

        # ===== TEST 10: Empty includes =====
        {
            "name": "includes=[] (empty list)",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=[],
                limit=1,
            ),
        },

        # ===== TEST 11: Navigation property syntax =====
        {
            "name": "includes=['COCUS'] (navigation property)",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=["COCUS"],
                limit=1,
            ),
        },

        # ===== TEST 12: Mixed case variations =====
        {
            "name": "includes=['ID', 'VIN', 'MAKE', 'MODEL'] (uppercase)",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=["ID", "VIN", "MAKE", "MODEL"],
                limit=1,
            ),
        },

        # ===== TEST 13: Table.Column notation =====
        {
            "name": "includes=['VHVIN.Id', 'VHVIN.Vin']",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=["VHVIN.Id", "VHVIN.Vin", "VHVIN.Make", "VHVIN.Model"],
                limit=1,
            ),
        },

        # ===== TEST 14: Try many fields (subset of all) =====
        {
            "name": "includes with 20 fields",
            "criteria": DbSearchCriteria(
                where=f'Id eq "{test_id}"',
                includes=[
                    "Id", "Vin", "Make", "Model", "ModelYear", "ModelNbr",
                    "Series", "BodyStyle", "Transmission", "Cylinders",
                    "ExtColor", "IntColor", "Odom", "OdomTyp", "HrsEngine",
                    "Condition", "Status", "TypId", "CusId", "BrnId"
                ],
                limit=1,
            ),
        },
    ]

    # Run all tests
    logger.info("\n" + "=" * 80)
    logger.info("RUNNING COLUMN SELECTION TESTS...")
    logger.info("=" * 80 + "\n")

    results = []

    for i, test in enumerate(test_cases, 1):
        logger.info(f"TEST {i}/{len(test_cases)}: {test['name']}")
        logger.info("-" * 80)

        try:
            result = client.dispatch(
                "excede_sdk.excede_api_client.api.vehicle.post_api_search_vehicle",
                body=test["criteria"],
            )

            if not result or not result.items:
                logger.warning("  ✗ No results returned")
                results.append({
                    "test": test["name"],
                    "status": "NO_RESULTS",
                    "size": 0,
                    "reduction": 0,
                })
                continue

            response_size = get_response_size(result)
            reduction_pct = ((baseline_size - response_size) / baseline_size * 100) if baseline_size > 0 else 0

            vehicle = result.items[0]
            non_none_fields = sum(1 for attr in dir(vehicle) if not attr.startswith("_") for val in [getattr(vehicle, attr, None)]
                                 if val is not None and not str(val).startswith('Unset'))

            logger.info(f"  ✓ Response size: {response_size:,} bytes ({reduction_pct:.1f}% reduction)")
            logger.info(f"  ✓ Non-None fields: {non_none_fields}")

            # Check specific fields
            has_id = hasattr(vehicle, 'id') and vehicle.id is not None
            has_vin = hasattr(vehicle, 'vin') and vehicle.vin is not None
            has_make = hasattr(vehicle, 'make') and vehicle.make is not None
            has_model = hasattr(vehicle, 'model') and vehicle.model is not None

            logger.info(f"  ✓ Has Id: {has_id}, Vin: {has_vin}, Make: {has_make}, Model: {has_model}")

            results.append({
                "test": test["name"],
                "status": "SUCCESS",
                "size": response_size,
                "reduction": reduction_pct,
                "non_none_fields": non_none_fields,
                "has_requested_fields": has_id and has_vin and has_make and has_model,
            })

            # If we see significant reduction, this might be working!
            if reduction_pct > 50:
                logger.info(f"  🎉 SIGNIFICANT REDUCTION DETECTED! This syntax might work!")

        except Exception as e:
            logger.error(f"  ✗ ERROR: {str(e)}")
            results.append({
                "test": test["name"],
                "status": "ERROR",
                "error": str(e),
                "size": 0,
                "reduction": 0,
            })

        logger.info("")

    # Summary report
    logger.info("\n" + "=" * 80)
    logger.info("SUMMARY REPORT")
    logger.info("=" * 80)
    logger.info(f"Baseline size: {baseline_size:,} bytes\n")

    # Sort by reduction percentage
    successful_tests = [r for r in results if r["status"] == "SUCCESS"]
    successful_tests.sort(key=lambda x: x["reduction"], reverse=True)

    logger.info("Results sorted by data reduction:")
    logger.info("-" * 80)

    for result in successful_tests:
        indicator = "🎉" if result["reduction"] > 50 else "✓" if result["reduction"] > 10 else "→"
        logger.info(f"{indicator} {result['test']}")
        logger.info(f"   Size: {result['size']:,} bytes ({result['reduction']:.1f}% reduction)")
        logger.info(f"   Non-None fields: {result['non_none_fields']}")
        logger.info(f"   Has requested fields: {result['has_requested_fields']}")
        logger.info("")

    # Failed tests
    failed_tests = [r for r in results if r["status"] != "SUCCESS"]
    if failed_tests:
        logger.info("\nFailed tests:")
        logger.info("-" * 80)
        for result in failed_tests:
            logger.info(f"✗ {result['test']}")
            if "error" in result:
                logger.info(f"   Error: {result['error']}")
            logger.info("")

    # Best result
    if successful_tests:
        best = successful_tests[0]
        if best["reduction"] > 10:
            logger.info("=" * 80)
            logger.info("🏆 BEST RESULT:")
            logger.info("=" * 80)
            logger.info(f"Syntax: {best['test']}")
            logger.info(f"Reduction: {best['reduction']:.1f}%")
            logger.info(f"Size: {best['size']:,} bytes (vs baseline {baseline_size:,} bytes)")
            logger.info("=" * 80)
        else:
            logger.info("=" * 80)
            logger.info("⚠️  NO SIGNIFICANT REDUCTION FOUND")
            logger.info("=" * 80)
            logger.info("The 'includes' parameter may be for navigation properties ($expand)")
            logger.info("not column selection ($select). Excede API may not support $select.")
            logger.info("=" * 80)


if __name__ == "__main__":
    try:
        test_vehicle_search()
    except Exception as e:
        logger.error(f"Test script failed: {e}", exc_info=True)
        sys.exit(1)

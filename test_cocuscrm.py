"""
Quick test to debug COCUSCRM customer-employee links.
"""
from app.deps import get_excede_sdk
from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

def test_cocuscrm():
    """Test COCUSCRM customer-employee lookup."""

    sdk = get_excede_sdk()

    # Test with a known employee ID
    emp_id = "152"  # ANDREW KOLBE from the test output

    print(f"Testing COCUSCRM lookup for employee: {emp_id}")
    print("=" * 60)

    # Search COCUSCRM for this employee
    where = f'EmpId == "{emp_id}"'
    criteria = DbSearchCriteria(where=where, limit=50)

    print(f"Query: {where}")
    print()

    result = sdk.dispatch(
        "excede_sdk.excede_api_client.api.customer_employee.post_api_search_customer_employee",
        body=criteria
    )

    print(f"Result type: {type(result)}")
    print(f"Has 'items' attr: {hasattr(result, 'items')}")

    if hasattr(result, 'items'):
        items = result.items
        print(f"Items type: {type(items)}")
        print(f"Number of items: {len(items) if items else 0}")

        if items:
            print("\nFirst 5 customer links:")
            for i, item in enumerate(items[:5]):
                print(f"\n  Item {i+1}:")
                print(f"    Type: {type(item)}")
                print(f"    CusId: {getattr(item, 'cus_id', 'N/A')}")
                print(f"    EmpId: {getattr(item, 'emp_id', 'N/A')}")
                print(f"    Id: {getattr(item, 'id', 'N/A')}")
        else:
            print("\nNo items found!")
    else:
        print("Result doesn't have 'items' attribute")
        print(f"Result: {result}")

if __name__ == "__main__":
    test_cocuscrm()

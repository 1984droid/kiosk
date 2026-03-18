"""
Test parts sales lookup for specific customers and date range.
"""
from datetime import datetime
from app.deps import get_excede_sdk
from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

def test_parts_sales():
    """Test PTSLS (parts sales) lookup."""

    sdk = get_excede_sdk()

    # Test with known customer IDs from COCUSCRM
    test_customers = ["103653", "101978", "105126"]

    # Last month date range
    from datetime import date
    import calendar
    today = date.today()
    if today.month == 1:
        last_month = 12
        last_year = today.year - 1
    else:
        last_month = today.month - 1
        last_year = today.year

    start = datetime(last_year, last_month, 1)
    # End is first day of next month for exclusive query
    if last_month == 12:
        end = datetime(last_year + 1, 1, 1)
    else:
        end = datetime(last_year, last_month + 1, 1)

    print(f"Testing parts sales for customers: {test_customers}")
    print(f"Date range: {start} to {end}")
    print("=" * 60)

    # Build WHERE clause
    ids_clause = " or ".join([f'BillCusId == "{cid}"' for cid in test_customers])
    where = (
        f"Posted == 1 and "
        f"DateInvoice >= DateTime({start.year},{start.month},{start.day}) and "
        f"DateInvoice < DateTime({end.year},{end.month},{end.day}) and "
        f"({ids_clause})"
    )

    print(f"\nQuery: {where[:200]}...")
    print()

    criteria = DbSearchCriteria(where=where, limit=100)

    result = sdk.dispatch(
        "excede_sdk.excede_api_client.api.part_order.post_api_search_part_order",
        body=criteria
    )

    print(f"Result type: {type(result)}")
    if hasattr(result, 'items'):
        items = result.items
        print(f"Number of parts sales: {len(items) if items else 0}")

        if items:
            print("\nFirst 3 parts sales:")
            for i, item in enumerate(items[:3]):
                print(f"\n  Sale {i+1}:")
                print(f"    BillCusId: {getattr(item, 'bill_cus_id', 'N/A')}")
                print(f"    BrnId: {getattr(item, 'brn_id', 'N/A')}")
                print(f"    AmtSubtotal: {getattr(item, 'amt_subtotal', 0)}")
                print(f"    AmtCost: {getattr(item, 'amt_cost', 0)}")
                print(f"    DateInvoice: {getattr(item, 'date_invoice', 'N/A')}")
                print(f"    Posted: {getattr(item, 'posted', 'N/A')}")
        else:
            print("\nNo parts sales found!")
            print("\nTrying with CusId instead of BillCusId...")

            # Try with CusId field
            ids_clause2 = " or ".join([f'CusId == "{cid}"' for cid in test_customers])
            where2 = (
                f"Posted == 1 and "
                f"DateInvoice >= DateTime({start.year},{start.month},{start.day}) and "
                f"DateInvoice < DateTime({end.year},{end.month},{end.day}) and "
                f"({ids_clause2})"
            )
            criteria2 = DbSearchCriteria(where=where2, limit=100)
            result2 = sdk.dispatch(
                "excede_sdk.excede_api_client.api.part_order.post_api_search_part_order",
                body=criteria2
            )

            if hasattr(result2, 'items') and result2.items:
                print(f"Found {len(result2.items)} sales with CusId!")
            else:
                print("Still no sales found with CusId either")
    else:
        print("Result doesn't have items")

if __name__ == "__main__":
    test_parts_sales()

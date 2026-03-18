"""
Quick test script for sales report generation.

Usage:
    python test_sales_report.py
"""
from datetime import datetime
from app.deps import get_excede_sdk
from app.infrastructure.excede_client import ExcedeGateway
from app.services.sales_report_service import SalesReportService

def test_sales_report():
    """Test sales report generation for November 2024."""

    # Get service
    sdk = get_excede_sdk()
    gateway = ExcedeGateway(sdk)
    service = SalesReportService(gateway)

    # Create request
    from app.schemas.sales_report import SalesReportRequest

    # Last month (November 2025)
    from datetime import date
    today = date.today()
    if today.month == 1:
        last_month = 12
        last_year = today.year - 1
    else:
        last_month = today.month - 1
        last_year = today.year

    # Get last day of last month
    import calendar
    last_day = calendar.monthrange(last_year, last_month)[1]

    request = SalesReportRequest(
        start_date=datetime(last_year, last_month, 1),
        end_date=datetime(last_year, last_month, last_day),
        branch_201="201",
        roles=[612, 620, 626, 631],
        posted_only=True,
        output_format="csv",
        use_pending=False,
        auto_promote=False
    )

    print(f"Generating report for {request.start_date} to {request.end_date}")
    print(f"Roles: {request.roles}")
    print(f"Branch 201: {request.branch_201}")
    print()

    # Debug: Test customer lookup for one employee
    print("=== DEBUG: Testing customer lookup ===")
    salesmen = service._get_salesmen(request.roles)
    if salesmen:
        test_emp = salesmen[0]
        print(f"Testing employee: {test_emp.name} ({test_emp.emp_id})")
        customers = service._get_emp_customers(test_emp.emp_id)
        print(f"Found {len(customers)} customers: {list(customers)[:5]}")
        print()

    # Generate report
    rows = service.generate_sales_by_salesman(request)

    print(f"Generated {len(rows)} rows")
    print()

    # Show first few rows with data
    count = 0
    for row in rows:
        if row.custs > 0 or row.parts_201 or row.parts_other or row.labor_201 or row.labor_other:
            print(f"Employee: {row.name} ({row.emp_id}) - Role: {row.role}")
            print(f"  Customers: {row.custs}")
            print(f"  Parts 201: ${row.parts_201:,.2f}")
            print(f"  Parts Other: ${row.parts_other:,.2f}")
            print(f"  Labor 201: ${row.labor_201:,.2f}")
            print(f"  Labor Other: ${row.labor_other:,.2f}")
            print(f"  Cost 201: ${row.cost_parts_201:,.2f}")
            print(f"  Cost Other: ${row.cost_parts_other:,.2f}")
            if row.commission:
                print(f"  Commission: ${row.commission:,.2f}")
            print()
            count += 1
            if count >= 5:
                break

    if count == 0:
        print("⚠️  No rows with data found!")
        print("\nShowing all rows:")
        for row in rows[:5]:
            print(f"  {row.name} ({row.emp_id}) - custs={row.custs}, parts_201={row.parts_201}, parts_other={row.parts_other}")
    else:
        print(f"Showing first {count} rows with data (total {len(rows)} rows)")

    return rows

if __name__ == "__main__":
    test_sales_report()

"""
Advanced Query & Reporting System
Aggregations, analytics, and complex multi-table reporting endpoints
"""

from datetime import datetime, timedelta
from django.db.models import Sum, Count, Avg, Min, Max, Q, F, ExpressionWrapper, DecimalField
from django.db.models.functions import TruncDate, TruncWeek, TruncMonth, TruncYear
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response
from core.models import Branch, Employee, ServiceOrder, PartsOrder, EmployeePunch, Customer
from core.cache import cache_response, CacheTimeouts


# ============================================================================
# AGGREGATION HELPERS
# ============================================================================

def parse_date_range(request):
    """Parse date range from request parameters"""
    # Get period type (day, week, month, year)
    period = request.query_params.get('period', 'day')

    # Get date range
    days = int(request.query_params.get('days', 30))
    end_date = timezone.now()
    start_date = end_date - timedelta(days=days)

    # Allow custom date range
    if 'start_date' in request.query_params:
        start_date = datetime.fromisoformat(request.query_params['start_date'])
    if 'end_date' in request.query_params:
        end_date = datetime.fromisoformat(request.query_params['end_date'])

    return start_date, end_date, period


def get_trunc_function(period):
    """Get appropriate truncation function for period"""
    return {
        'day': TruncDate,
        'week': TruncWeek,
        'month': TruncMonth,
        'year': TruncYear,
    }.get(period, TruncDate)


# ============================================================================
# DASHBOARD STATISTICS
# ============================================================================

@api_view(['GET'])
@cache_response(timeout=CacheTimeouts.STATS)
def dashboard_stats(request):
    """
    Comprehensive dashboard statistics

    GET /api/v1/dashboard/stats/

    Query parameters:
    - days: Number of days to look back (default: 30)
    - brn_id: Filter by branch (optional)
    """
    start_date, end_date, _ = parse_date_range(request)
    brn_id = request.query_params.get('brn_id')

    # Base queryset
    so_qs = ServiceOrder.objects.filter(
        date_invoice__gte=start_date,
        date_invoice__lte=end_date
    )
    po_qs = PartsOrder.objects.filter(
        date_invoice__gte=start_date,
        date_invoice__lte=end_date
    )

    if brn_id:
        so_qs = so_qs.filter(brn_id=brn_id)
        po_qs = po_qs.filter(brn_id=brn_id)

    # Service Order stats
    so_stats = so_qs.aggregate(
        total_orders=Count('id'),
        total_revenue=Sum('amt_total'),
        total_labor=Sum('amt_labor'),
        total_parts=Sum('amt_parts'),
        avg_order_value=Avg('amt_total'),
        avg_labor=Avg('amt_labor'),
        avg_parts=Avg('amt_parts'),
    )

    # Parts Order stats
    po_stats = po_qs.aggregate(
        total_orders=Count('id'),
        total_revenue=Sum('amt_total'),
        avg_order_value=Avg('amt_total'),
    )

    # Customer stats
    active_customers = Customer.objects.filter(active=True).count()
    total_customers = Customer.objects.count()

    # Employee stats
    active_employees = Employee.objects.filter(active=True).count()
    total_employees = Employee.objects.count()

    # Currently clocked in
    clocked_in = EmployeePunch.objects.filter(date_end__isnull=True).count()

    # Branch stats
    active_branches = Branch.objects.filter(active=True).count()

    return Response({
        'period': {
            'start_date': start_date.isoformat(),
            'end_date': end_date.isoformat(),
            'days': (end_date - start_date).days,
        },
        'service_orders': {
            **so_stats,
            'total_revenue': float(so_stats['total_revenue'] or 0),
            'total_labor': float(so_stats['total_labor'] or 0),
            'total_parts': float(so_stats['total_parts'] or 0),
            'avg_order_value': float(so_stats['avg_order_value'] or 0),
            'avg_labor': float(so_stats['avg_labor'] or 0),
            'avg_parts': float(so_stats['avg_parts'] or 0),
        },
        'parts_orders': {
            **po_stats,
            'total_revenue': float(po_stats['total_revenue'] or 0),
            'avg_order_value': float(po_stats['avg_order_value'] or 0),
        },
        'combined_revenue': float((so_stats['total_revenue'] or 0) + (po_stats['total_revenue'] or 0)),
        'customers': {
            'active': active_customers,
            'total': total_customers,
            'inactive': total_customers - active_customers,
        },
        'employees': {
            'active': active_employees,
            'total': total_employees,
            'clocked_in': clocked_in,
        },
        'branches': {
            'active': active_branches,
        }
    })


# ============================================================================
# TIME-SERIES AGGREGATIONS
# ============================================================================

@api_view(['GET'])
@cache_response(timeout=CacheTimeouts.STATS)
def revenue_by_period(request):
    """
    Revenue aggregated by time period

    GET /api/v1/analytics/revenue/

    Query parameters:
    - period: day, week, month, year (default: day)
    - days: Number of days to look back (default: 30)
    - brn_id: Filter by branch (optional)
    """
    start_date, end_date, period = parse_date_range(request)
    brn_id = request.query_params.get('brn_id')

    trunc_func = get_trunc_function(period)

    # Service Orders
    so_qs = ServiceOrder.objects.filter(
        date_invoice__gte=start_date,
        date_invoice__lte=end_date
    )
    if brn_id:
        so_qs = so_qs.filter(brn_id=brn_id)

    so_by_period = so_qs.annotate(
        period=trunc_func('date_invoice')
    ).values('period').annotate(
        orders=Count('id'),
        revenue=Sum('amt_total'),
        labor=Sum('amt_labor'),
        parts=Sum('amt_parts'),
    ).order_by('period')

    # Parts Orders
    po_qs = PartsOrder.objects.filter(
        date_invoice__gte=start_date,
        date_invoice__lte=end_date
    )
    if brn_id:
        po_qs = po_qs.filter(brn_id=brn_id)

    po_by_period = po_qs.annotate(
        period=trunc_func('date_invoice')
    ).values('period').annotate(
        orders=Count('id'),
        revenue=Sum('amt_total'),
    ).order_by('period')

    # Format results
    service_data = [
        {
            'period': item['period'].isoformat() if item['period'] else None,
            'orders': item['orders'],
            'revenue': float(item['revenue'] or 0),
            'labor': float(item['labor'] or 0),
            'parts': float(item['parts'] or 0),
        }
        for item in so_by_period
    ]

    parts_data = [
        {
            'period': item['period'].isoformat() if item['period'] else None,
            'orders': item['orders'],
            'revenue': float(item['revenue'] or 0),
        }
        for item in po_by_period
    ]

    return Response({
        'period_type': period,
        'service_orders': service_data,
        'parts_orders': parts_data,
    })


@api_view(['GET'])
@cache_response(timeout=CacheTimeouts.STATS)
def sales_by_branch(request):
    """
    Sales aggregated by branch

    GET /api/v1/analytics/sales-by-branch/

    Query parameters:
    - days: Number of days to look back (default: 30)
    """
    start_date, end_date, _ = parse_date_range(request)

    # Service Orders by branch
    so_by_branch = ServiceOrder.objects.filter(
        date_invoice__gte=start_date,
        date_invoice__lte=end_date
    ).values(
        'brn_id',
        brn_name=F('brn_id__brn_name')
    ).annotate(
        orders=Count('id'),
        revenue=Sum('amt_total'),
        labor=Sum('amt_labor'),
        parts=Sum('amt_parts'),
        avg_order_value=Avg('amt_total'),
    ).order_by('-revenue')

    # Parts Orders by branch
    po_by_branch = PartsOrder.objects.filter(
        date_invoice__gte=start_date,
        date_invoice__lte=end_date
    ).values(
        'brn_id',
        brn_name=F('brn_id__brn_name')
    ).annotate(
        orders=Count('id'),
        revenue=Sum('amt_total'),
    ).order_by('-revenue')

    # Format results
    service_data = [
        {
            'brn_id': item['brn_id'],
            'brn_name': item['brn_name'],
            'orders': item['orders'],
            'revenue': float(item['revenue'] or 0),
            'labor': float(item['labor'] or 0),
            'parts': float(item['parts'] or 0),
            'avg_order_value': float(item['avg_order_value'] or 0),
        }
        for item in so_by_branch
    ]

    parts_data = [
        {
            'brn_id': item['brn_id'],
            'brn_name': item['brn_name'],
            'orders': item['orders'],
            'revenue': float(item['revenue'] or 0),
        }
        for item in po_by_branch
    ]

    return Response({
        'service_orders': service_data,
        'parts_orders': parts_data,
    })


# ============================================================================
# EMPLOYEE PERFORMANCE REPORTS
# ============================================================================

@api_view(['GET'])
@cache_response(timeout=CacheTimeouts.STATS)
def employee_performance(request):
    """
    Employee performance metrics

    GET /api/v1/analytics/employee-performance/

    Query parameters:
    - days: Number of days to look back (default: 30)
    - brn_id: Filter by branch (optional)
    - top_n: Number of top employees to return (default: 10)
    """
    start_date, end_date, _ = parse_date_range(request)
    brn_id = request.query_params.get('brn_id')
    top_n = int(request.query_params.get('top_n', 10))

    # Service order operations by employee
    from core.models import ServiceOrderOperation

    qs = ServiceOrderOperation.objects.filter(
        service_order__date_invoice__gte=start_date,
        service_order__date_invoice__lte=end_date
    ).exclude(emp_id__isnull=True)

    if brn_id:
        qs = qs.filter(service_order__brn_id=brn_id)

    performance = qs.values(
        'emp_id',
        emp_name=F('emp_id__emp_fname'),
        emp_lname=F('emp_id__emp_lname')
    ).annotate(
        operations=Count('id'),
        hours_sold=Sum('hours_sold'),
        hours_actual=Sum('hours_actual'),
        labor_revenue=Sum('labor_amount'),
        avg_efficiency=Avg(
            ExpressionWrapper(
                F('hours_sold') / F('hours_actual'),
                output_field=DecimalField()
            )
        )
    ).order_by('-labor_revenue')[:top_n]

    # Time tracking by employee
    punches = EmployeePunch.objects.filter(
        date_start__gte=start_date,
        date_start__lte=end_date,
        date_end__isnull=False
    )

    if brn_id:
        punches = punches.filter(emp_id__brn_id=brn_id)

    time_stats = punches.values('emp_id').annotate(
        total_hours=Sum('mins_elapsed') / 60.0,
        punches=Count('id'),
    )

    # Combine data
    time_dict = {item['emp_id']: item for item in time_stats}

    results = []
    for item in performance:
        emp_id = item['emp_id']
        time_data = time_dict.get(emp_id, {})

        results.append({
            'emp_id': emp_id,
            'name': f"{item['emp_name']} {item['emp_lname']}",
            'operations': item['operations'],
            'hours_sold': float(item['hours_sold'] or 0),
            'hours_actual': float(item['hours_actual'] or 0),
            'labor_revenue': float(item['labor_revenue'] or 0),
            'efficiency_percent': float((item['avg_efficiency'] or 1) * 100),
            'total_hours_worked': float(time_data.get('total_hours', 0)),
            'punch_count': time_data.get('punches', 0),
        })

    return Response({
        'period': {
            'start_date': start_date.isoformat(),
            'end_date': end_date.isoformat(),
        },
        'employees': results,
    })


# ============================================================================
# CUSTOMER ANALYTICS
# ============================================================================

@api_view(['GET'])
@cache_response(timeout=CacheTimeouts.STATS)
def customer_analytics(request):
    """
    Customer analytics and insights

    GET /api/v1/analytics/customers/

    Query parameters:
    - days: Number of days to look back (default: 30)
    - top_n: Number of top customers to return (default: 20)
    """
    start_date, end_date, _ = parse_date_range(request)
    top_n = int(request.query_params.get('top_n', 20))

    # Top customers by revenue
    top_customers = ServiceOrder.objects.filter(
        date_invoice__gte=start_date,
        date_invoice__lte=end_date
    ).exclude(cus_id__isnull=True).values(
        'cus_id',
        cus_name=F('cus_id__cus_name'),
        cus_type=F('cus_id__cus_type')
    ).annotate(
        orders=Count('id'),
        total_revenue=Sum('amt_total'),
        total_labor=Sum('amt_labor'),
        total_parts=Sum('amt_parts'),
        avg_order_value=Avg('amt_total'),
        first_order=Min('date_invoice'),
        last_order=Max('date_invoice'),
    ).order_by('-total_revenue')[:top_n]

    results = [
        {
            'cus_id': item['cus_id'],
            'cus_name': item['cus_name'],
            'cus_type': item['cus_type'],
            'orders': item['orders'],
            'total_revenue': float(item['total_revenue'] or 0),
            'total_labor': float(item['total_labor'] or 0),
            'total_parts': float(item['total_parts'] or 0),
            'avg_order_value': float(item['avg_order_value'] or 0),
            'first_order': item['first_order'].isoformat() if item['first_order'] else None,
            'last_order': item['last_order'].isoformat() if item['last_order'] else None,
        }
        for item in top_customers
    ]

    # Customer distribution by type
    customer_types = Customer.objects.values('cus_type').annotate(
        count=Count('id')
    ).order_by('-count')

    return Response({
        'top_customers': results,
        'customer_types': list(customer_types),
    })


# ============================================================================
# COMPLEX FILTERS & SEARCH
# ============================================================================

@api_view(['GET'])
def advanced_search(request):
    """
    Advanced multi-table search

    GET /api/v1/search/

    Query parameters:
    - q: Search query (searches across multiple fields)
    - type: comma-separated types (customer, employee, service_order)
    - limit: Max results per type (default: 10)
    """
    query = request.query_params.get('q', '').strip()
    types = request.query_params.get('type', 'customer,employee,service_order').split(',')
    limit = int(request.query_params.get('limit', 10))

    if not query:
        return Response({'error': 'Query parameter "q" is required'}, status=400)

    results = {}

    # Search customers
    if 'customer' in types:
        customers = Customer.objects.filter(
            Q(cus_name__icontains=query) |
            Q(cus_phone__icontains=query) |
            Q(cus_email__icontains=query)
        )[:limit]

        results['customers'] = [
            {
                'cus_id': c.cus_id,
                'cus_name': c.cus_name,
                'cus_phone': c.cus_phone,
                'cus_type': c.cus_type,
            }
            for c in customers
        ]

    # Search employees
    if 'employee' in types:
        employees = Employee.objects.filter(
            Q(emp_fname__icontains=query) |
            Q(emp_lname__icontains=query) |
            Q(emp_id__icontains=query)
        )[:limit]

        results['employees'] = [
            {
                'emp_id': e.emp_id,
                'name': e.full_name,
                'title': e.emp_title,
                'brn_name': e.brn_id.brn_name if e.brn_id else None,
            }
            for e in employees
        ]

    # Search service orders
    if 'service_order' in types:
        orders = ServiceOrder.objects.filter(
            Q(id__icontains=query) |
            Q(cus_id__cus_name__icontains=query)
        ).select_related('brn_id', 'cus_id')[:limit]

        results['service_orders'] = [
            {
                'id': o.id,
                'customer': o.cus_id.cus_name if o.cus_id else None,
                'branch': o.brn_id.brn_name if o.brn_id else None,
                'date_invoice': o.date_invoice.isoformat() if o.date_invoice else None,
                'amt_total': float(o.amt_total),
            }
            for o in orders
        ]

    return Response({
        'query': query,
        'results': results,
    })

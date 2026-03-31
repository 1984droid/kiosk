"""
Core app URL configuration
API v1 endpoints with router registration
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    BranchViewSet,
    EmployeeViewSet,
    EmployeePunchViewSet,
    CustomerViewSet,
    ServiceOrderViewSet,
    PartsOrderViewSet,
    PartsTransferViewSet,
)
from .reporting import (
    dashboard_stats,
    revenue_by_period,
    sales_by_branch,
    employee_performance,
)

# Create API router
router = DefaultRouter()

# Register viewsets
router.register(r'branches', BranchViewSet, basename='branch')
router.register(r'employees', EmployeeViewSet, basename='employee')
router.register(r'employee-punches', EmployeePunchViewSet, basename='employee-punch')
router.register(r'customers', CustomerViewSet, basename='customer')
router.register(r'service-orders', ServiceOrderViewSet, basename='service-order')
router.register(r'parts-orders', PartsOrderViewSet, basename='parts-order')
router.register(r'parts-transfers', PartsTransferViewSet, basename='parts-transfer')

urlpatterns = [
    path('', include(router.urls)),
    # Reporting endpoints
    path('reporting/dashboard/', dashboard_stats, name='dashboard-stats'),
    path('reporting/revenue-by-period/', revenue_by_period, name='revenue-by-period'),
    path('reporting/sales-by-branch/', sales_by_branch, name='sales-by-branch'),
    path('reporting/employee-performance/', employee_performance, name='employee-performance'),
]

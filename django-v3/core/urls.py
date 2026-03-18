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
]

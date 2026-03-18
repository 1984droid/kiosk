"""
Django REST Framework ViewSets
Provides API endpoints with filtering, search, pagination, and custom actions
"""

from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend, FilterSet, CharFilter, DateTimeFilter, BooleanFilter
from django.db.models import Sum, Count, Avg, Q
from django.utils import timezone
from django.core.cache import cache
from datetime import timedelta

from .cache import cache_response, CacheTimeouts, CacheKeyBuilder, CacheWarmer

from .models import (
    Branch,
    Employee,
    EmployeePunch,
    Customer,
    ServiceOrder,
    ServiceOrderOperation,
    ServiceOrderItem,
    PartsOrder,
    PartsOrderItem,
    PartsTransfer,
    PartsTransferItem,
)
from .serializers import (
    BranchSerializer,
    EmployeeSerializer,
    EmployeePunchSerializer,
    CustomerSerializer,
    ServiceOrderListSerializer,
    ServiceOrderDetailSerializer,
    ServiceOrderOperationSerializer,
    ServiceOrderItemSerializer,
    PartsOrderListSerializer,
    PartsOrderDetailSerializer,
    PartsOrderItemSerializer,
    PartsTransferListSerializer,
    PartsTransferDetailSerializer,
    PartsTransferItemSerializer,
)


# ============================================================================
# FILTER SETS
# ============================================================================


class ServiceOrderFilter(FilterSet):
    """Advanced filtering for service orders"""

    brn_id = CharFilter(field_name="brn_id__brn_id")
    cus_id = CharFilter(field_name="cus_id__cus_id")
    emp_id = CharFilter(field_name="emp_id__emp_id")
    date_invoice_after = DateTimeFilter(field_name="date_invoice", lookup_expr="gte")
    date_invoice_before = DateTimeFilter(field_name="date_invoice", lookup_expr="lte")
    date_closed_after = DateTimeFilter(field_name="date_closed", lookup_expr="gte")
    date_closed_before = DateTimeFilter(field_name="date_closed", lookup_expr="lte")
    is_closed = BooleanFilter(field_name="date_closed", lookup_expr="isnull", exclude=True)
    estimate = BooleanFilter(field_name="estimate")
    min_total = CharFilter(field_name="amt_subtotal", lookup_expr="gte")
    max_total = CharFilter(field_name="amt_subtotal", lookup_expr="lte")

    class Meta:
        model = ServiceOrder
        fields = [
            "brn_id",
            "cus_id",
            "emp_id",
            "estimate",
            "status_code",
        ]


class EmployeePunchFilter(FilterSet):
    """Advanced filtering for employee punches"""

    emp_id = CharFilter(field_name="emp_id__emp_id")
    punch_type = CharFilter(field_name="punch_type")
    date_start_after = DateTimeFilter(field_name="date_start", lookup_expr="gte")
    date_start_before = DateTimeFilter(field_name="date_start", lookup_expr="lte")
    clocked_in = BooleanFilter(field_name="date_end", lookup_expr="isnull")

    class Meta:
        model = EmployeePunch
        fields = ["emp_id", "punch_type"]


class PartsOrderFilter(FilterSet):
    """Advanced filtering for parts orders"""

    brn_id = CharFilter(field_name="brn_id__brn_id")
    cus_id = CharFilter(field_name="cus_id__cus_id")
    date_invoice_after = DateTimeFilter(field_name="date_invoice", lookup_expr="gte")
    date_invoice_before = DateTimeFilter(field_name="date_invoice", lookup_expr="lte")

    class Meta:
        model = PartsOrder
        fields = ["brn_id", "cus_id"]


class PartsTransferFilter(FilterSet):
    """Advanced filtering for parts transfers"""

    from_brn_id = CharFilter(field_name="from_brn_id__brn_id")
    to_brn_id = CharFilter(field_name="to_brn_id__brn_id")
    date_created_after = DateTimeFilter(field_name="date_created", lookup_expr="gte")
    date_created_before = DateTimeFilter(field_name="date_created", lookup_expr="lte")
    status = CharFilter(field_name="status")

    class Meta:
        model = PartsTransfer
        fields = ["from_brn_id", "to_brn_id", "status"]


# ============================================================================
# VIEWSETS - MASTER DATA
# ============================================================================


class BranchViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Branch API endpoint

    list: Get all branches
    retrieve: Get a specific branch by ID
    stats: Get branch statistics
    """

    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    lookup_field = "brn_id"
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["brn_name", "brn_desc"]
    ordering_fields = ["brn_id", "brn_name"]
    ordering = ["brn_id"]

    @cache_response(timeout=CacheTimeouts.BRANCH)
    def list(self, request, *args, **kwargs):
        """List all branches with caching"""
        return super().list(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.BRANCH)
    def retrieve(self, request, *args, **kwargs):
        """Retrieve a single branch with caching"""
        return super().retrieve(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.STATS)
    @action(detail=True, methods=["get"])
    def stats(self, request, brn_id=None):
        """Get statistics for a specific branch"""
        branch = self.get_object()

        # Date range from query params (default: last 30 days)
        days = int(request.query_params.get("days", 30))
        end_date = timezone.now()
        start_date = end_date - timedelta(days=days)

        # Service order stats
        service_orders = ServiceOrder.objects.filter(
            brn_id=branch, date_invoice__gte=start_date, date_invoice__lte=end_date
        )

        stats = {
            "branch_id": branch.brn_id,
            "branch_name": branch.brn_name,
            "period_days": days,
            "start_date": start_date,
            "end_date": end_date,
            "service_orders": {
                "count": service_orders.count(),
                "total_revenue": service_orders.aggregate(Sum("amt_subtotal"))[
                    "amt_subtotal__sum"
                ]
                or 0,
                "total_labor": service_orders.aggregate(Sum("amt_labor"))[
                    "amt_labor__sum"
                ]
                or 0,
                "total_parts": service_orders.aggregate(Sum("amt_parts"))[
                    "amt_parts__sum"
                ]
                or 0,
                "avg_revenue": service_orders.aggregate(Avg("amt_subtotal"))[
                    "amt_subtotal__avg"
                ]
                or 0,
            },
            "employees": {
                "total": Employee.objects.filter(brn_id=branch, active=True).count(),
                "clocked_in": EmployeePunch.objects.filter(
                    emp_id__brn_id=branch, date_end__isnull=True
                ).count(),
            },
        }

        return Response(stats)


class EmployeeViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Employee API endpoint

    list: Get all employees
    retrieve: Get a specific employee by ID
    punches: Get time punches for an employee
    stats: Get employee statistics
    """

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    lookup_field = "emp_id"
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["brn_id", "active"]
    search_fields = ["emp_fname", "emp_lname", "emp_title"]
    ordering_fields = ["emp_id", "emp_lname", "emp_fname"]
    ordering = ["emp_lname", "emp_fname"]

    @cache_response(timeout=CacheTimeouts.EMPLOYEE)
    def list(self, request, *args, **kwargs):
        """List all employees with caching"""
        return super().list(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.EMPLOYEE)
    def retrieve(self, request, *args, **kwargs):
        """Retrieve a single employee with caching"""
        return super().retrieve(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.EMPLOYEE_PUNCH)
    @action(detail=True, methods=["get"])
    def punches(self, request, emp_id=None):
        """Get time punches for this employee"""
        employee = self.get_object()
        days = int(request.query_params.get("days", 7))
        start_date = timezone.now() - timedelta(days=days)

        punches = EmployeePunch.objects.filter(
            emp_id=employee, date_start__gte=start_date
        ).order_by("-date_start")

        serializer = EmployeePunchSerializer(punches, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["get"])
    def stats(self, request, emp_id=None):
        """Get statistics for this employee"""
        employee = self.get_object()
        days = int(request.query_params.get("days", 30))
        start_date = timezone.now() - timedelta(days=days)

        punches = EmployeePunch.objects.filter(
            emp_id=employee, date_start__gte=start_date, date_end__isnull=False
        )

        total_mins = punches.aggregate(Sum("mins_elapsed"))["mins_elapsed__sum"] or 0

        stats = {
            "emp_id": employee.emp_id,
            "full_name": employee.full_name,
            "period_days": days,
            "total_hours": round(total_mins / 60.0, 2),
            "total_punches": punches.count(),
            "avg_hours_per_day": round((total_mins / 60.0) / days, 2) if days > 0 else 0,
            "currently_clocked_in": EmployeePunch.objects.filter(
                emp_id=employee, date_end__isnull=True
            ).exists(),
        }

        return Response(stats)


class EmployeePunchViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Employee Punch/Time Entry API endpoint

    list: Get all time punches with filtering
    retrieve: Get a specific punch by ID
    clocked_in: Get all currently clocked-in employees
    """

    queryset = EmployeePunch.objects.all().select_related("emp_id")
    serializer_class = EmployeePunchSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = EmployeePunchFilter
    ordering_fields = ["date_start", "date_end", "mins_elapsed"]
    ordering = ["-date_start"]

    @cache_response(timeout=CacheTimeouts.EMPLOYEE_PUNCH)
    def list(self, request, *args, **kwargs):
        """List all employee punches with caching"""
        return super().list(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.EMPLOYEE_PUNCH)
    def retrieve(self, request, *args, **kwargs):
        """Retrieve a single employee punch with caching"""
        return super().retrieve(request, *args, **kwargs)

    @cache_response(timeout=60)  # 1 minute cache for real-time data
    @action(detail=False, methods=["get"])
    def clocked_in(self, request):
        """Get all employees currently clocked in"""
        punches = EmployeePunch.objects.filter(date_end__isnull=True).select_related(
            "emp_id"
        )
        serializer = self.get_serializer(punches, many=True)
        return Response(serializer.data)


class CustomerViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Customer API endpoint

    list: Get all customers with search and filtering
    retrieve: Get a specific customer by ID
    """

    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    lookup_field = "cus_id"
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["active", "cus_type"]
    search_fields = ["cus_name", "cus_phone", "cus_email"]
    ordering_fields = ["cus_id", "cus_name"]
    ordering = ["cus_name"]

    @cache_response(timeout=CacheTimeouts.CUSTOMER)
    def list(self, request, *args, **kwargs):
        """List all customers with caching"""
        return super().list(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.CUSTOMER)
    def retrieve(self, request, *args, **kwargs):
        """Retrieve a single customer with caching"""
        return super().retrieve(request, *args, **kwargs)


# ============================================================================
# VIEWSETS - SERVICE ORDERS
# ============================================================================


class ServiceOrderViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Service Order (Repair Order) API endpoint

    list: Get all service orders (without nested children for performance)
    retrieve: Get a specific service order with operations and items
    operations: Get operations for a specific service order
    items: Get items for a specific service order
    """

    queryset = ServiceOrder.objects.all().select_related("brn_id", "cus_id", "emp_id")
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ServiceOrderFilter
    search_fields = ["id", "cus_id__cus_name", "unt_id"]
    ordering_fields = ["date_invoice", "amt_subtotal", "created_at"]
    ordering = ["-date_invoice"]

    def get_serializer_class(self):
        """Use different serializers for list vs detail"""
        if self.action == "retrieve":
            return ServiceOrderDetailSerializer
        return ServiceOrderListSerializer

    @cache_response(timeout=CacheTimeouts.SERVICE_ORDER)
    def list(self, request, *args, **kwargs):
        """List all service orders with caching"""
        return super().list(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.SERVICE_ORDER)
    def retrieve(self, request, *args, **kwargs):
        """Retrieve a single service order with caching"""
        return super().retrieve(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.SERVICE_ORDER)
    @action(detail=True, methods=["get"])
    def operations(self, request, pk=None):
        """Get operations for this service order"""
        service_order = self.get_object()
        operations = ServiceOrderOperation.objects.filter(
            service_order=service_order
        ).select_related("emp_id")
        serializer = ServiceOrderOperationSerializer(operations, many=True)
        return Response(serializer.data)

    @cache_response(timeout=CacheTimeouts.SERVICE_ORDER)
    @action(detail=True, methods=["get"])
    def items(self, request, pk=None):
        """Get items for this service order"""
        service_order = self.get_object()
        items = ServiceOrderItem.objects.filter(service_order=service_order)
        serializer = ServiceOrderItemSerializer(items, many=True)
        return Response(serializer.data)


# ============================================================================
# VIEWSETS - PARTS ORDERS
# ============================================================================


class PartsOrderViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Parts Order API endpoint

    list: Get all parts orders (without nested items)
    retrieve: Get a specific parts order with items
    items: Get items for a specific parts order
    """

    queryset = PartsOrder.objects.all().select_related("brn_id", "cus_id", "emp_id")
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = PartsOrderFilter
    search_fields = ["id", "cus_id__cus_name"]
    ordering_fields = ["date_invoice", "amt_total", "created_at"]
    ordering = ["-date_invoice"]

    def get_serializer_class(self):
        """Use different serializers for list vs detail"""
        if self.action == "retrieve":
            return PartsOrderDetailSerializer
        return PartsOrderListSerializer

    @cache_response(timeout=CacheTimeouts.PARTS_ORDER)
    def list(self, request, *args, **kwargs):
        """List all parts orders with caching"""
        return super().list(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.PARTS_ORDER)
    def retrieve(self, request, *args, **kwargs):
        """Retrieve a single parts order with caching"""
        return super().retrieve(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.PARTS_ORDER)
    @action(detail=True, methods=["get"])
    def items(self, request, pk=None):
        """Get items for this parts order"""
        parts_order = self.get_object()
        items = PartsOrderItem.objects.filter(parts_order=parts_order)
        serializer = PartsOrderItemSerializer(items, many=True)
        return Response(serializer.data)


# ============================================================================
# VIEWSETS - PARTS TRANSFERS
# ============================================================================


class PartsTransferViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Parts Transfer API endpoint

    list: Get all parts transfers (without nested items)
    retrieve: Get a specific parts transfer with items
    items: Get items for a specific parts transfer
    """

    queryset = PartsTransfer.objects.all().select_related(
        "from_brn_id", "to_brn_id", "emp_id"
    )
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = PartsTransferFilter
    search_fields = ["id"]
    ordering_fields = ["date_created", "date_shipped", "total_cost"]
    ordering = ["-date_created"]

    def get_serializer_class(self):
        """Use different serializers for list vs detail"""
        if self.action == "retrieve":
            return PartsTransferDetailSerializer
        return PartsTransferListSerializer

    @cache_response(timeout=CacheTimeouts.PARTS_TRANSFER)
    def list(self, request, *args, **kwargs):
        """List all parts transfers with caching"""
        return super().list(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.PARTS_TRANSFER)
    def retrieve(self, request, *args, **kwargs):
        """Retrieve a single parts transfer with caching"""
        return super().retrieve(request, *args, **kwargs)

    @cache_response(timeout=CacheTimeouts.PARTS_TRANSFER)
    @action(detail=True, methods=["get"])
    def items(self, request, pk=None):
        """Get items for this parts transfer"""
        transfer = self.get_object()
        items = PartsTransferItem.objects.filter(transfer=transfer)
        serializer = PartsTransferItemSerializer(items, many=True)
        return Response(serializer.data)

"""
Django REST Framework Serializers
Provides JSON serialization for all Excede models with nested relationships
"""

from rest_framework import serializers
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


# ============================================================================
# MASTER DATA SERIALIZERS
# ============================================================================


class BranchSerializer(serializers.ModelSerializer):
    """Branch serializer with goal fields"""

    class Meta:
        model = Branch
        fields = [
            "brn_id",
            "brn_name",
            "brn_desc",
            "active",
            "weekly_labor_goal",
            "weekly_parts_goal",
            "weekly_total_goal",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]


class EmployeeSerializer(serializers.ModelSerializer):
    """Employee serializer with computed full name"""

    brn_name = serializers.CharField(source="brn_id.brn_name", read_only=True)
    full_name = serializers.CharField(read_only=True)

    class Meta:
        model = Employee
        fields = [
            "emp_id",
            "brn_id",
            "brn_name",
            "emp_fname",
            "emp_lname",
            "full_name",
            "emp_title",
            "active",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["full_name", "synced_at", "created_at"]


class EmployeePunchSerializer(serializers.ModelSerializer):
    """Employee punch/time entry serializer with calculated fields"""

    emp_name = serializers.CharField(source="emp_id.full_name", read_only=True)
    duration_hours = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )
    is_clocked_in = serializers.BooleanField(read_only=True)

    class Meta:
        model = EmployeePunch
        fields = [
            "id",
            "emp_id",
            "emp_name",
            "parent_punch_id",
            "punch_type",
            "description",
            "reason",
            "date_start",
            "date_end",
            "mins_elapsed",
            "duration_hours",
            "hours_type",
            "cost_per_hour",
            "is_clocked_in",
            "updated_by_emp_id",
            "date_updated",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["duration_hours", "is_clocked_in", "synced_at", "created_at"]


class CustomerSerializer(serializers.ModelSerializer):
    """Customer serializer"""

    class Meta:
        model = Customer
        fields = [
            "cus_id",
            "cus_name",
            "cus_type",
            "cus_phone",
            "cus_email",
            "active",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]


# ============================================================================
# SERVICE ORDER SERIALIZERS
# ============================================================================


class ServiceOrderOperationSerializer(serializers.ModelSerializer):
    """Service order operation (job line) serializer"""

    emp_name = serializers.CharField(source="emp_id.full_name", read_only=True)

    class Meta:
        model = ServiceOrderOperation
        fields = [
            "id",
            "service_order_id",
            "line_num",
            "op_code",
            "op_description",
            "emp_id",
            "emp_name",
            "hours_sold",
            "hours_actual",
            "hours_flat_rate",
            "labor_rate",
            "labor_amount",
            "warranty",
            "internal",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]


class ServiceOrderItemSerializer(serializers.ModelSerializer):
    """Service order item (parts line) serializer"""

    class Meta:
        model = ServiceOrderItem
        fields = [
            "id",
            "service_order_id",
            "line_num",
            "part_number",
            "description",
            "qty_ordered",
            "qty_shipped",
            "unit_price",
            "unit_cost",
            "total_price",
            "total_cost",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]


class ServiceOrderListSerializer(serializers.ModelSerializer):
    """Service order list serializer (without nested children for performance)"""

    brn_name = serializers.CharField(source="brn_id.brn_name", read_only=True)
    cus_name = serializers.CharField(source="cus_id.cus_name", read_only=True)
    labor_profit = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )
    parts_profit = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )
    total_profit = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )

    class Meta:
        model = ServiceOrder
        fields = [
            "id",
            "brn_id",
            "brn_name",
            "cus_id",
            "cus_name",
            "date_invoice",
            "date_created",
            "date_closed",
            "amt_labor",
            "amt_parts",
            "amt_sublet",
            "amt_misc",
            "amt_tax",
            "amt_subtotal",
            "amt_cost_parts",
            "labor_profit",
            "parts_profit",
            "total_profit",
            "estimate",
            "status_code",
            "synced_at",
            "created_at",
        ]
        read_only_fields = [
            "labor_profit",
            "parts_profit",
            "total_profit",
            "synced_at",
            "created_at",
        ]


class ServiceOrderDetailSerializer(serializers.ModelSerializer):
    """Service order detail serializer with nested operations and items"""

    brn_name = serializers.CharField(source="brn_id.brn_name", read_only=True)
    cus_name = serializers.CharField(source="cus_id.cus_name", read_only=True)
    labor_profit = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )
    parts_profit = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )
    total_profit = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )

    # Nested relationships
    operations = ServiceOrderOperationSerializer(many=True, read_only=True)
    items = ServiceOrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = ServiceOrder
        fields = [
            "id",
            "brn_id",
            "brn_name",
            "cus_id",
            "cus_name",
            "emp_id",
            "date_invoice",
            "date_created",
            "date_closed",
            "amt_labor",
            "amt_parts",
            "amt_sublet",
            "amt_misc",
            "amt_tax",
            "amt_subtotal",
            "amt_cost_parts",
            "labor_profit",
            "parts_profit",
            "total_profit",
            "estimate",
            "status_code",
            "operations",
            "items",
            "synced_at",
            "created_at",
        ]
        read_only_fields = [
            "labor_profit",
            "parts_profit",
            "total_profit",
            "synced_at",
            "created_at",
        ]


# ============================================================================
# PARTS ORDER SERIALIZERS
# ============================================================================


class PartsOrderItemSerializer(serializers.ModelSerializer):
    """Parts order item serializer"""

    class Meta:
        model = PartsOrderItem
        fields = [
            "id",
            "parts_order_id",
            "line_num",
            "part_number",
            "description",
            "qty_sold",
            "unit_price",
            "unit_cost",
            "total_price",
            "total_cost",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]


class PartsOrderListSerializer(serializers.ModelSerializer):
    """Parts order list serializer (without nested items)"""

    brn_name = serializers.CharField(source="brn_id.brn_name", read_only=True)
    cus_name = serializers.CharField(source="cus_id.cus_name", read_only=True)

    class Meta:
        model = PartsOrder
        fields = [
            "id",
            "brn_id",
            "brn_name",
            "cus_id",
            "cus_name",
            "emp_id",
            "date_invoice",
            "date_created",
            "amt_parts",
            "amt_cost_parts",
            "amt_tax",
            "amt_total",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]


class PartsOrderDetailSerializer(serializers.ModelSerializer):
    """Parts order detail serializer with nested items"""

    brn_name = serializers.CharField(source="brn_id.brn_name", read_only=True)
    cus_name = serializers.CharField(source="cus_id.cus_name", read_only=True)
    items = PartsOrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = PartsOrder
        fields = [
            "id",
            "brn_id",
            "brn_name",
            "cus_id",
            "cus_name",
            "emp_id",
            "date_invoice",
            "date_created",
            "amt_parts",
            "amt_cost_parts",
            "amt_tax",
            "amt_total",
            "items",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]


# ============================================================================
# PARTS TRANSFER SERIALIZERS
# ============================================================================


class PartsTransferItemSerializer(serializers.ModelSerializer):
    """Parts transfer item serializer"""

    class Meta:
        model = PartsTransferItem
        fields = [
            "id",
            "transfer_id",
            "line_num",
            "part_number",
            "description",
            "qty_transferred",
            "unit_cost",
            "total_cost",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]


class PartsTransferListSerializer(serializers.ModelSerializer):
    """Parts transfer list serializer (without nested items)"""

    from_brn_name = serializers.CharField(
        source="from_brn_id.brn_name", read_only=True
    )
    to_brn_name = serializers.CharField(source="to_brn_id.brn_name", read_only=True)

    class Meta:
        model = PartsTransfer
        fields = [
            "id",
            "from_brn_id",
            "from_brn_name",
            "to_brn_id",
            "to_brn_name",
            "emp_id",
            "date_created",
            "date_shipped",
            "date_received",
            "status",
            "total_cost",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]


class PartsTransferDetailSerializer(serializers.ModelSerializer):
    """Parts transfer detail serializer with nested items"""

    from_brn_name = serializers.CharField(
        source="from_brn_id.brn_name", read_only=True
    )
    to_brn_name = serializers.CharField(source="to_brn_id.brn_name", read_only=True)
    items = PartsTransferItemSerializer(many=True, read_only=True)

    class Meta:
        model = PartsTransfer
        fields = [
            "id",
            "from_brn_id",
            "from_brn_name",
            "to_brn_id",
            "to_brn_name",
            "emp_id",
            "date_created",
            "date_shipped",
            "date_received",
            "status",
            "total_cost",
            "items",
            "synced_at",
            "created_at",
        ]
        read_only_fields = ["synced_at", "created_at"]

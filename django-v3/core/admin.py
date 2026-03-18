"""
Django admin configuration for Excede models
"""

from django.contrib import admin
from django.utils.html import format_html
from .models import (
    APIKey,
    APIKeyUsageLog,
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
# API KEY AUTHENTICATION ADMIN
# ============================================================================


@admin.register(APIKey)
class APIKeyAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "key_display",
        "status_badge",
        "total_requests",
        "last_used_at",
        "rate_limit_per_hour",
        "created_at",
    )
    list_filter = ("is_active", "is_read_only", "created_at")
    search_fields = ("name", "description", "key", "created_by")
    ordering = ("-created_at",)
    readonly_fields = ("key", "created_at", "last_used_at", "total_requests")

    fieldsets = (
        (
            "Key Info",
            {
                "fields": (
                    "name",
                    "description",
                    "key",
                    "created_by",
                )
            },
        ),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_read_only",
                    "allowed_endpoints",
                    "rate_limit_per_hour",
                )
            },
        ),
        (
            "Expiration",
            {
                "fields": ("expires_at",)
            },
        ),
        (
            "Usage Stats",
            {
                "fields": (
                    "total_requests",
                    "last_used_at",
                    "created_at",
                ),
                "classes": ("collapse",),
            },
        ),
    )

    def key_display(self, obj):
        """Display truncated key"""
        return f"{obj.key[:20]}..."
    key_display.short_description = "API Key"

    def status_badge(self, obj):
        """Show status with color badge"""
        if obj.is_valid():
            return format_html(
                '<span style="background-color: #28a745; color: white; padding: 3px 10px; border-radius: 3px;">Active</span>'
            )
        else:
            return format_html(
                '<span style="background-color: #dc3545; color: white; padding: 3px 10px; border-radius: 3px;">Inactive</span>'
            )
    status_badge.short_description = "Status"


@admin.register(APIKeyUsageLog)
class APIKeyUsageLogAdmin(admin.ModelAdmin):
    list_display = (
        "timestamp",
        "api_key",
        "method",
        "endpoint",
        "status_code_badge",
        "response_time_ms",
        "ip_address",
    )
    list_filter = ("status_code", "method", "timestamp")
    search_fields = ("endpoint", "ip_address", "api_key__name")
    ordering = ("-timestamp",)
    readonly_fields = (
        "api_key",
        "timestamp",
        "endpoint",
        "method",
        "ip_address",
        "user_agent",
        "status_code",
        "response_time_ms",
        "query_params",
        "error_message",
    )
    date_hierarchy = "timestamp"

    fieldsets = (
        (
            "Request Info",
            {
                "fields": (
                    "api_key",
                    "timestamp",
                    "method",
                    "endpoint",
                    "query_params",
                )
            },
        ),
        (
            "Client Info",
            {
                "fields": (
                    "ip_address",
                    "user_agent",
                )
            },
        ),
        (
            "Response Info",
            {
                "fields": (
                    "status_code",
                    "response_time_ms",
                    "error_message",
                )
            },
        ),
    )

    def status_code_badge(self, obj):
        """Show status code with color"""
        color = "#28a745"  # green
        if obj.status_code >= 400:
            color = "#dc3545"  # red
        elif obj.status_code >= 300:
            color = "#ffc107"  # yellow

        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px;">{}</span>',
            color,
            obj.status_code
        )
    status_code_badge.short_description = "Status"

    def has_add_permission(self, request):
        """Disable manual creation of logs"""
        return False

    def has_change_permission(self, request, obj=None):
        """Make logs read-only"""
        return False


# ============================================================================
# MASTER DATA ADMIN
# ============================================================================


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("brn_id", "brn_name", "active", "synced_at")
    list_filter = ("active",)
    search_fields = ("brn_id", "brn_name")
    ordering = ("brn_id",)
    readonly_fields = ("synced_at", "created_at")


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("emp_id", "full_name", "emp_title", "brn_id", "active", "synced_at")
    list_filter = ("active", "brn_id")
    search_fields = ("emp_id", "emp_fname", "emp_lname", "emp_title")
    ordering = ("emp_lname", "emp_fname")
    readonly_fields = ("synced_at", "created_at")


@admin.register(EmployeePunch)
class EmployeePunchAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "emp_id",
        "punch_type",
        "date_start",
        "date_end",
        "duration_hours",
        "description",
    )
    list_filter = ("punch_type", "hours_type", "date_start")
    search_fields = ("emp_id__emp_id", "emp_id__emp_fname", "emp_id__emp_lname", "description")
    ordering = ("-date_start",)
    readonly_fields = ("duration_hours", "is_clocked_in", "synced_at", "created_at")
    date_hierarchy = "date_start"

    fieldsets = (
        (
            "Punch Info",
            {
                "fields": (
                    "id",
                    "emp_id",
                    "parent_punch_id",
                    "punch_type",
                    "description",
                    "reason",
                )
            },
        ),
        (
            "Time Tracking",
            {
                "fields": (
                    "date_start",
                    "date_end",
                    "mins_elapsed",
                    "duration_hours",
                    "is_clocked_in",
                )
            },
        ),
        (
            "Classification",
            {
                "fields": (
                    "hours_type",
                    "cost_per_hour",
                )
            },
        ),
        (
            "Audit Info",
            {
                "fields": (
                    "updated_by_emp_id",
                    "date_updated",
                ),
                "classes": ("collapse",),
            },
        ),
        (
            "Sync Info",
            {
                "fields": ("synced_at", "created_at"),
                "classes": ("collapse",),
            },
        ),
    )


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("cus_id", "cus_name", "cus_type", "cus_phone", "active", "synced_at")
    list_filter = ("active", "cus_type")
    search_fields = ("cus_id", "cus_name", "cus_phone", "cus_email")
    ordering = ("cus_name",)
    readonly_fields = ("synced_at", "created_at")


# ============================================================================
# SERVICE OPERATIONS ADMIN
# ============================================================================


class ServiceOrderOperationInline(admin.TabularInline):
    model = ServiceOrderOperation
    extra = 0
    readonly_fields = ("synced_at",)
    fields = (
        "line_num",
        "op_code",
        "emp_id",
        "hours_sold",
        "hours_actual",
        "labor_amount",
        "warranty",
        "internal",
    )


class ServiceOrderItemInline(admin.TabularInline):
    model = ServiceOrderItem
    extra = 0
    readonly_fields = ("synced_at",)
    fields = (
        "line_num",
        "part_number",
        "qty_shipped",
        "unit_price",
        "total_price",
        "total_cost",
    )


@admin.register(ServiceOrder)
class ServiceOrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "brn_id",
        "date_invoice",
        "amt_labor",
        "amt_parts",
        "amt_subtotal",
        "status_code",
        "synced_at",
    )
    list_filter = ("brn_id", "status_code", "estimate", "date_invoice")
    search_fields = ("id", "cus_id__cus_name")
    date_hierarchy = "date_invoice"
    ordering = ("-date_invoice",)
    readonly_fields = ("synced_at", "created_at", "labor_profit", "parts_profit", "total_profit")
    inlines = [ServiceOrderOperationInline, ServiceOrderItemInline]

    fieldsets = (
        (
            "Order Info",
            {
                "fields": (
                    "id",
                    "brn_id",
                    "cus_id",
                    "emp_id",
                    "sls_typ_id",
                    "status_code",
                    "estimate",
                )
            },
        ),
        (
            "Dates",
            {
                "fields": (
                    "date_created",
                    "date_promised",
                    "date_invoice",
                    "date_closed",
                )
            },
        ),
        (
            "Revenue",
            {
                "fields": (
                    "amt_labor",
                    "amt_parts",
                    "amt_sublet",
                    "amt_misc",
                    "amt_supplies",
                    "amt_diagnostic",
                    "amt_subtotal",
                    "amt_tax",
                    "amt_total",
                )
            },
        ),
        (
            "Costs",
            {
                "fields": (
                    "amt_cost_parts",
                    "amt_cost_sublet",
                    "amt_cost_misc",
                    "amt_cost_total",
                )
            },
        ),
        (
            "Calculated Profit",
            {
                "fields": (
                    "labor_profit",
                    "parts_profit",
                    "total_profit",
                )
            },
        ),
        (
            "Sync Info",
            {
                "fields": ("synced_at", "created_at"),
                "classes": ("collapse",),
            },
        ),
    )


# ============================================================================
# PARTS SALES ADMIN (Branch 180)
# ============================================================================


class PartsOrderItemInline(admin.TabularInline):
    model = PartsOrderItem
    extra = 0
    readonly_fields = ("synced_at",)
    fields = (
        "line_num",
        "part_number",
        "qty_shipped",
        "unit_price",
        "total_price",
        "total_cost",
    )


@admin.register(PartsOrder)
class PartsOrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "brn_id",
        "date_invoice",
        "amt_parts",
        "amt_cost_parts",
        "amt_total",
        "synced_at",
    )
    list_filter = ("brn_id", "date_invoice")
    search_fields = ("id", "cus_id__cus_name")
    date_hierarchy = "date_invoice"
    ordering = ("-date_invoice",)
    readonly_fields = ("synced_at", "created_at")
    inlines = [PartsOrderItemInline]


# ============================================================================
# PARTS TRANSFER ADMIN (Branch 180 support)
# ============================================================================


class PartsTransferItemInline(admin.TabularInline):
    model = PartsTransferItem
    extra = 0
    readonly_fields = ("synced_at",)
    fields = (
        "line_num",
        "part_number",
        "qty_transferred",
        "unit_cost",
        "total_cost",
    )


@admin.register(PartsTransfer)
class PartsTransferAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "from_brn_id",
        "to_brn_id",
        "date_created",
        "date_received",
        "status",
        "synced_at",
    )
    list_filter = ("from_brn_id", "to_brn_id", "status", "date_created")
    search_fields = ("id",)
    date_hierarchy = "date_created"
    ordering = ("-date_created",)
    readonly_fields = ("synced_at", "created_at")
    inlines = [PartsTransferItemInline]

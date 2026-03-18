"""
Excede Backend - Core Models
Synced from Excede ERP via pyodbc

All tables maintain sync timestamps and are read-only from the API perspective.
Data flows: Excede DB (SQL Server) -> Django DB (PostgreSQL) -> REST API
"""

import secrets
from django.db import models
from django.utils import timezone


# ============================================================================
# API KEY AUTHENTICATION
# ============================================================================


class APIKey(models.Model):
    """
    API Key model for authentication
    Provides secure API access with usage tracking and permissions
    """

    key = models.CharField(max_length=64, unique=True, primary_key=True, editable=False)
    name = models.CharField(max_length=100, help_text="Descriptive name for this API key")
    description = models.TextField(blank=True, help_text="Purpose or application using this key")

    # Permissions
    is_active = models.BooleanField(default=True, help_text="Key can be used for authentication")
    is_read_only = models.BooleanField(default=True, help_text="Key has read-only access")
    allowed_endpoints = models.JSONField(
        default=list,
        blank=True,
        help_text="List of allowed endpoint patterns. Empty = all endpoints allowed"
    )

    # Rate limiting
    rate_limit_per_hour = models.IntegerField(
        default=10000,
        help_text="Maximum requests per hour for this key"
    )

    # Usage tracking
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.CharField(max_length=100, blank=True, help_text="Who created this key")
    last_used_at = models.DateTimeField(null=True, blank=True)
    total_requests = models.BigIntegerField(default=0)

    # Expiration
    expires_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Optional expiration date for this key"
    )

    class Meta:
        db_table = "api_keys"
        verbose_name = "API Key"
        verbose_name_plural = "API Keys"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["is_active", "expires_at"]),
            models.Index(fields=["last_used_at"]),
        ]

    def __str__(self):
        return f"{self.name} ({'active' if self.is_active else 'inactive'})"

    @classmethod
    def generate_key(cls):
        """Generate a secure random API key"""
        return f"excede_{secrets.token_urlsafe(40)}"

    def save(self, *args, **kwargs):
        if not self.key:
            self.key = self.generate_key()
        super().save(*args, **kwargs)

    def is_valid(self):
        """Check if key is valid (active and not expired)"""
        if not self.is_active:
            return False
        if self.expires_at and timezone.now() > self.expires_at:
            return False
        return True

    def record_usage(self):
        """Record that this key was just used"""
        self.last_used_at = timezone.now()
        self.total_requests += 1
        self.save(update_fields=["last_used_at", "total_requests"])


class APIKeyUsageLog(models.Model):
    """
    Detailed usage logging for API keys
    Tracks every request for audit and analytics
    """

    api_key = models.ForeignKey(
        APIKey,
        on_delete=models.CASCADE,
        related_name="usage_logs"
    )
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)

    # Request details
    endpoint = models.CharField(max_length=255)
    method = models.CharField(max_length=10)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)

    # Response details
    status_code = models.IntegerField()
    response_time_ms = models.IntegerField(help_text="Response time in milliseconds")

    # Additional metadata
    query_params = models.JSONField(default=dict, blank=True)
    error_message = models.TextField(blank=True)

    class Meta:
        db_table = "api_key_usage_logs"
        verbose_name = "API Key Usage Log"
        verbose_name_plural = "API Key Usage Logs"
        ordering = ["-timestamp"]
        indexes = [
            models.Index(fields=["api_key", "-timestamp"]),
            models.Index(fields=["endpoint", "-timestamp"]),
            models.Index(fields=["status_code"]),
        ]

    def __str__(self):
        return f"{self.api_key.name} - {self.method} {self.endpoint} ({self.status_code})"


# ============================================================================
# EXCEDE CORE MODELS (Match Database Schema Exactly)
# ============================================================================


class Branch(models.Model):
    """
    COMBN - Branch/Location information
    Sync: Daily
    """

    brn_id = models.CharField(max_length=10, primary_key=True, verbose_name="Branch ID")
    brn_name = models.CharField(max_length=100, verbose_name="Branch Name")
    brn_desc = models.CharField(max_length=200, blank=True, null=True, verbose_name="Description")
    active = models.BooleanField(default=True, verbose_name="Active")

    # Goals
    weekly_labor_goal = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    weekly_parts_goal = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    weekly_total_goal = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "branches"
        verbose_name = "Branch"
        verbose_name_plural = "Branches"
        ordering = ["brn_id"]

    def __str__(self):
        return f"{self.brn_id} - {self.brn_name}"


class Employee(models.Model):
    """
    COMEMP - Employee information
    Sync: Daily
    """

    emp_id = models.CharField(max_length=20, primary_key=True, verbose_name="Employee ID")
    emp_fname = models.CharField(max_length=50, verbose_name="First Name")
    emp_lname = models.CharField(max_length=50, verbose_name="Last Name")
    emp_title = models.CharField(max_length=50, blank=True, null=True, verbose_name="Job Title")

    # Employment details
    brn_id = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        db_column="brn_id",
        related_name="employees",
        verbose_name="Home Branch",
    )
    active = models.BooleanField(default=True, verbose_name="Active")

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "employees"
        verbose_name = "Employee"
        verbose_name_plural = "Employees"
        ordering = ["emp_lname", "emp_fname"]
        indexes = [
            models.Index(fields=["brn_id"]),
            models.Index(fields=["active"]),
        ]

    def __str__(self):
        return f"{self.emp_id} - {self.full_name}"

    @property
    def full_name(self):
        """Return full name of employee"""
        return f"{self.emp_fname} {self.emp_lname}"


class EmployeePunch(models.Model):
    """
    COEPH - Employee Punches/Time Entries
    Sync: Every 5 minutes
    """

    id = models.IntegerField(primary_key=True, verbose_name="Punch ID")

    # Foreign keys
    emp_id = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        db_column="emp_id",
        related_name="punches",
        verbose_name="Employee",
    )
    parent_punch_id = models.IntegerField(
        null=True, blank=True, verbose_name="Parent Punch ID"
    )

    # Punch details
    punch_type = models.IntegerField(verbose_name="Punch Type")
    description = models.CharField(
        max_length=200, blank=True, null=True, verbose_name="Description"
    )
    reason = models.CharField(
        max_length=200, blank=True, null=True, verbose_name="Reason"
    )

    # Time tracking
    date_start = models.DateTimeField(db_index=True, verbose_name="Start Time")
    date_end = models.DateTimeField(
        null=True, blank=True, verbose_name="End Time"
    )
    mins_elapsed = models.IntegerField(default=0, verbose_name="Minutes Elapsed")

    # Hours classification
    hours_type = models.IntegerField(
        default=0, verbose_name="Hours Type"
    )
    cost_per_hour = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Cost Per Hour"
    )

    # Audit fields
    updated_by_emp_id = models.CharField(
        max_length=20, blank=True, null=True, verbose_name="Updated By"
    )
    date_updated = models.DateTimeField(
        null=True, blank=True, verbose_name="Last Updated"
    )

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "employee_punches"
        verbose_name = "Employee Punch"
        verbose_name_plural = "Employee Punches"
        ordering = ["-date_start"]
        indexes = [
            models.Index(fields=["emp_id", "-date_start"]),
            models.Index(fields=["date_start"]),
            models.Index(fields=["punch_type"]),
            models.Index(fields=["parent_punch_id"]),
        ]

    def __str__(self):
        return f"Punch {self.id} - {self.emp_id} at {self.date_start}"

    @property
    def duration_hours(self):
        """Calculate duration in hours"""
        if self.mins_elapsed:
            return round(self.mins_elapsed / 60.0, 2)
        return 0.0

    @property
    def is_clocked_in(self):
        """Check if this is an open punch (no end time)"""
        return self.date_end is None


class Customer(models.Model):
    """
    COCUS - Customer information
    Sync: Daily
    """

    cus_id = models.CharField(max_length=50, primary_key=True, verbose_name="Customer ID")
    cus_name = models.CharField(max_length=100, verbose_name="Customer Name")
    cus_type = models.CharField(max_length=20, blank=True, null=True, verbose_name="Customer Type")
    cus_phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Phone")
    cus_email = models.CharField(max_length=100, blank=True, null=True, verbose_name="Email")
    active = models.BooleanField(default=True, verbose_name="Active")

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "customers"
        verbose_name = "Customer"
        verbose_name_plural = "Customers"
        ordering = ["cus_name"]
        indexes = [
            models.Index(fields=["cus_name"]),
            models.Index(fields=["active"]),
        ]

    def __str__(self):
        return f"{self.cus_id} - {self.cus_name}"


class ServiceOrder(models.Model):
    """
    SVSLS - Service Order Headers (Repair Orders)
    Sync: Every 5 minutes (incremental by DateInvoice)
    """

    id = models.CharField(max_length=50, primary_key=True, verbose_name="RO Number")

    # Foreign keys
    brn_id = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        db_column="brn_id",
        related_name="service_orders",
        verbose_name="Branch",
    )
    cus_id = models.ForeignKey(
        Customer,
        on_delete=models.SET_NULL,
        db_column="cus_id",
        related_name="service_orders",
        null=True,
        blank=True,
        verbose_name="Customer",
    )
    emp_id = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        db_column="emp_id",
        related_name="service_orders",
        null=True,
        blank=True,
        verbose_name="Service Writer",
    )

    # Order details
    sls_typ_id = models.CharField(
        max_length=20, blank=True, null=True, verbose_name="Order Type"
    )
    status_code = models.CharField(
        max_length=20, blank=True, null=True, verbose_name="Status"
    )
    estimate = models.BooleanField(default=False, verbose_name="Is Estimate")

    # Dates
    date_created = models.DateTimeField(null=True, blank=True, verbose_name="Created Date")
    date_promised = models.DateTimeField(
        null=True, blank=True, verbose_name="Promise Date"
    )
    date_invoice = models.DateTimeField(db_index=True, verbose_name="Invoice Date")
    date_closed = models.DateTimeField(null=True, blank=True, verbose_name="Closed Date")

    # Revenue amounts
    amt_labor = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Labor Revenue"
    )
    amt_parts = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Parts Revenue"
    )
    amt_sublet = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Sublet Revenue"
    )
    amt_misc = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Misc Revenue"
    )
    amt_supplies = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Shop Supplies"
    )
    amt_diagnostic = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Diagnostic Fee"
    )
    amt_subtotal = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Subtotal"
    )
    amt_tax = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Tax"
    )
    amt_total = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Total"
    )

    # Cost amounts
    amt_cost_parts = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Parts Cost"
    )
    amt_cost_sublet = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Sublet Cost"
    )
    amt_cost_misc = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Misc Cost"
    )
    amt_cost_total = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Total Cost"
    )

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "service_orders"
        verbose_name = "Service Order"
        verbose_name_plural = "Service Orders"
        ordering = ["-date_invoice"]

    def __str__(self):
        return f"RO {self.id}"

    @property
    def labor_profit(self):
        """Calculate labor profit (no labor cost in Excede)"""
        return self.amt_labor

    @property
    def parts_profit(self):
        """Calculate parts profit"""
        return self.amt_parts - self.amt_cost_parts

    @property
    def total_profit(self):
        """Calculate total profit"""
        return self.labor_profit + self.parts_profit


class ServiceOrderOperation(models.Model):
    """
    SVSLO - Service Order Operations (Labor Lines)
    Sync: Every 5 minutes
    """

    id = models.BigAutoField(primary_key=True)

    # Foreign keys
    service_order = models.ForeignKey(
        ServiceOrder,
        on_delete=models.CASCADE,
        db_column="service_order_id",
        related_name="operations",
        verbose_name="Service Order",
    )
    emp_id = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        db_column="emp_id",
        related_name="operations",
        null=True,
        blank=True,
        verbose_name="Technician",
    )

    # Operation details
    line_num = models.IntegerField(null=True, blank=True, verbose_name="Line Number")
    op_code = models.CharField(max_length=50, blank=True, null=True, verbose_name="Operation Code")
    op_description = models.TextField(blank=True, null=True, verbose_name="Description")

    # Labor tracking
    hours_sold = models.DecimalField(
        max_digits=6, decimal_places=2, default=0, verbose_name="Hours Sold"
    )
    hours_actual = models.DecimalField(
        max_digits=6, decimal_places=2, null=True, blank=True, verbose_name="Hours Actual"
    )
    hours_flat_rate = models.DecimalField(
        max_digits=6, decimal_places=2, null=True, blank=True, verbose_name="Flat Rate Hours"
    )
    labor_rate = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Labor Rate"
    )
    labor_amount = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Labor Amount"
    )

    # Flags
    warranty = models.BooleanField(default=False, verbose_name="Warranty Work")
    internal = models.BooleanField(default=False, verbose_name="Internal Work")

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "service_order_operations"
        verbose_name = "Service Order Operation"
        verbose_name_plural = "Service Order Operations"
        ordering = ["service_order", "line_num"]

    def __str__(self):
        return f"Op {self.id} - {self.service_order_id} Line {self.line_num}"


class ServiceOrderItem(models.Model):
    """
    SVSLI - Service Order Items (Parts Lines)
    Sync: Every 5 minutes
    """

    id = models.BigAutoField(primary_key=True)

    # Foreign keys
    service_order = models.ForeignKey(
        ServiceOrder,
        on_delete=models.CASCADE,
        db_column="service_order_id",
        related_name="items",
        verbose_name="Service Order",
    )

    # Item details
    line_num = models.IntegerField(null=True, blank=True, verbose_name="Line Number")
    part_number = models.CharField(max_length=100, verbose_name="Part Number")
    description = models.TextField(blank=True, null=True, verbose_name="Description")

    # Quantities
    qty_ordered = models.DecimalField(
        max_digits=8, decimal_places=2, null=True, blank=True, verbose_name="Qty Ordered"
    )
    qty_shipped = models.DecimalField(
        max_digits=8, decimal_places=2, null=True, blank=True, verbose_name="Qty Shipped"
    )

    # Pricing
    unit_price = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Unit Price"
    )
    unit_cost = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Unit Cost"
    )
    total_price = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Total Price"
    )
    total_cost = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Total Cost"
    )

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "service_order_items"
        verbose_name = "Service Order Item"
        verbose_name_plural = "Service Order Items"
        ordering = ["service_order", "line_num"]

    def __str__(self):
        return f"Item {self.id} - {self.service_order_id} Line {self.line_num}"


class PartsOrder(models.Model):
    """
    POSLS - Parts Order Headers (Counter Sales)
    Sync: Every 5 minutes
    """

    id = models.CharField(max_length=50, primary_key=True, verbose_name="Parts Order #")

    # Foreign keys
    brn_id = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        db_column="brn_id",
        related_name="parts_orders",
        verbose_name="Branch",
    )
    cus_id = models.ForeignKey(
        Customer,
        on_delete=models.SET_NULL,
        db_column="cus_id",
        related_name="parts_orders",
        null=True,
        blank=True,
        verbose_name="Customer",
    )
    emp_id = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        db_column="emp_id",
        related_name="parts_orders",
        null=True,
        blank=True,
        verbose_name="Counter Person",
    )

    # Dates
    date_invoice = models.DateTimeField(db_index=True, verbose_name="Invoice Date")
    date_created = models.DateTimeField(null=True, blank=True, verbose_name="Created Date")

    # Amounts
    amt_parts = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Parts Revenue"
    )
    amt_cost_parts = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Parts Cost"
    )
    amt_tax = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Tax"
    )
    amt_total = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Total"
    )

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "parts_orders"
        verbose_name = "Parts Order"
        verbose_name_plural = "Parts Orders"
        ordering = ["-date_invoice"]
        indexes = [
            models.Index(fields=["brn_id", "date_invoice"]),
            models.Index(fields=["date_invoice"]),
        ]

    def __str__(self):
        return f"PO {self.id}"


class PartsOrderItem(models.Model):
    """
    POSLI - Parts Order Items
    Sync: Every 5 minutes
    """

    id = models.BigAutoField(primary_key=True)

    # Foreign keys
    parts_order = models.ForeignKey(
        PartsOrder,
        on_delete=models.CASCADE,
        db_column="parts_order_id",
        related_name="items",
        verbose_name="Parts Order",
    )

    # Item details
    line_num = models.IntegerField(null=True, blank=True, verbose_name="Line Number")
    part_number = models.CharField(max_length=100, verbose_name="Part Number")
    description = models.TextField(blank=True, null=True, verbose_name="Description")

    # Quantities
    qty_sold = models.DecimalField(
        max_digits=8, decimal_places=2, default=0, verbose_name="Qty Sold"
    )

    # Pricing
    unit_price = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Unit Price"
    )
    unit_cost = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Unit Cost"
    )
    total_price = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Total Price"
    )
    total_cost = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Total Cost"
    )

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "parts_order_items"
        verbose_name = "Parts Order Item"
        verbose_name_plural = "Parts Order Items"
        ordering = ["parts_order", "line_num"]

    def __str__(self):
        return f"Item {self.id} - {self.parts_order_id} Line {self.line_num}"


class PartsTransfer(models.Model):
    """
    POTRF - Parts Transfer Headers (Transfers between branches)
    Sync: Daily
    """

    id = models.CharField(max_length=50, primary_key=True, verbose_name="Transfer #")

    # Foreign keys (branches)
    from_brn_id = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        db_column="from_brn_id",
        related_name="transfers_from",
        verbose_name="From Branch",
    )
    to_brn_id = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        db_column="to_brn_id",
        related_name="transfers_to",
        verbose_name="To Branch",
    )
    emp_id = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        db_column="emp_id",
        related_name="transfers",
        null=True,
        blank=True,
        verbose_name="Employee",
    )

    # Dates
    date_created = models.DateTimeField(null=True, blank=True, verbose_name="Created Date")
    date_shipped = models.DateTimeField(null=True, blank=True, verbose_name="Ship Date")
    date_received = models.DateTimeField(null=True, blank=True, verbose_name="Received Date")

    # Status
    status = models.CharField(max_length=20, blank=True, null=True, verbose_name="Status")
    total_cost = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Total Cost"
    )

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "parts_transfers"
        verbose_name = "Parts Transfer"
        verbose_name_plural = "Parts Transfers"
        ordering = ["-date_created"]

    def __str__(self):
        return f"Transfer {self.id} - {self.from_brn_id} to {self.to_brn_id}"


class PartsTransferItem(models.Model):
    """
    POTRI - Parts Transfer Items
    Sync: Daily
    """

    id = models.BigAutoField(primary_key=True)

    # Foreign keys
    transfer = models.ForeignKey(
        PartsTransfer,
        on_delete=models.CASCADE,
        db_column="transfer_id",
        related_name="items",
        verbose_name="Transfer",
    )

    # Item details
    line_num = models.IntegerField(null=True, blank=True, verbose_name="Line Number")
    part_number = models.CharField(max_length=100, verbose_name="Part Number")
    description = models.TextField(blank=True, null=True, verbose_name="Description")

    # Quantities
    qty_transferred = models.DecimalField(
        max_digits=8, decimal_places=2, default=0, verbose_name="Qty Transferred"
    )

    # Cost
    unit_cost = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Unit Cost"
    )
    total_cost = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Total Cost"
    )

    # Sync tracking
    synced_at = models.DateTimeField(auto_now=True, verbose_name="Last Synced")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "parts_transfer_items"
        verbose_name = "Parts Transfer Item"
        verbose_name_plural = "Parts Transfer Items"
        ordering = ["transfer", "line_num"]

    def __str__(self):
        return f"Item {self.id} - {self.transfer_id} Line {self.line_num}"

# app/schemas/batch_ro.py
"""
Pydantic schemas for Batch RO (Repair Order) operations.
Handles synchronization between Excede invoices and AutoIntegrate (Fleetio) repair orders.
"""
from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field


# ============================================================================
# Customer Whitelist Schemas
# ============================================================================

class CustomerWhitelistResponse(BaseModel):
    """Response containing the customer whitelist."""
    customer_ids: list[str] = Field(..., description="List of customer IDs enabled for AutoIntegrate sync")
    count: int = Field(..., description="Number of customers in whitelist")


class UpdateWhitelistRequest(BaseModel):
    """Request to update the customer whitelist."""
    customer_ids: list[str] = Field(..., description="New list of customer IDs (replaces existing)")


class AddCustomerRequest(BaseModel):
    """Request to add a customer to the whitelist."""
    customer_id: str = Field(..., description="Customer ID to add")


class RemoveCustomerRequest(BaseModel):
    """Request to remove a customer from the whitelist."""
    customer_id: str = Field(..., description="Customer ID to remove")


# ============================================================================
# Configuration Schemas
# ============================================================================

class BatchROConfig(BaseModel):
    """Configuration for batch RO processing operations."""

    # AutoIntegrate/Fleetio settings
    fleet_id: int = Field(default=12, description="AutoIntegrate fleet ID")
    contact_name: str = Field(default="Josh Vanderlaan", description="Contact name for ROs")
    phone: str = Field(default="616-997-0022", description="Phone number")
    phone_ext: str = Field(default="1210", description="Phone extension")

    # Customer mapping: Excede customer ID -> AutoIntegrate client ID
    # NOTE: This is optional. If not provided, mapping will be loaded from customer_whitelist.json
    customer_client_map: Optional[dict[str, int]] = Field(
        default=None,
        description="Map Excede customer IDs to AutoIntegrate client IDs. If not provided, uses mapping from customer_whitelist.json"
    )

    # Processing options
    submit_to_fleet: bool = Field(default=True, description="Auto-submit ROs to fleet after creation")
    add_payment_fee: bool = Field(default=True, description="Add electronic payment fee to cover AutoIntegrate charges")
    payment_fee_rate: float = Field(default=0.0435, description="Electronic payment fee rate (4.35%)")
    include_tax_in_fee: bool = Field(default=True, description="Include tax in fee calculation")
    ai_transaction_fee: float = Field(default=0.95, description="AI transaction fee amount")

    # Item type mappings (Excede ItmTyp -> AI category)
    itmtyp_labor: Optional[list[int]] = Field(default=[590, 595], description="Excede labor item type IDs")
    itmtyp_part: Optional[list[int]] = Field(default=[591, 597, 598], description="Excede part item type IDs")
    itmtyp_fee: Optional[list[int]] = Field(default=[594], description="Excede fee item type IDs")

    # Service code mappings
    job_service_map: Optional[dict[str, int]] = Field(default=None, description="JobId -> ServiceCodeId mapping")
    default_service_code_id: int = Field(default=4837, description="Default service code ID")

    # Labor and pricing
    labor_rate: float = Field(default=140.0, description="Default labor rate per hour")
    cause_id: int = Field(default=6, description="Default cause ID for AI")
    correction_id: int = Field(default=19, description="Default correction ID for AI")


# ============================================================================
# Request Schemas
# ============================================================================

class SyncCustomersRequest(BaseModel):
    """Request to sync invoices for one or more customers."""

    customer_ids: list[str] = Field(..., description="List of Excede customer IDs to sync")
    config: BatchROConfig = Field(..., description="Configuration for processing")
    dry_run: bool = Field(default=False, description="If true, only show what would be done")


class GetCustomerInvoicesRequest(BaseModel):
    """Request to get outstanding invoices for a customer."""

    customer_id: str = Field(..., description="Excede customer ID")
    cutoff_date: Optional[datetime] = Field(default=None, description="Statement cutoff date (default: now)")


class UploadInvoicesRequest(BaseModel):
    """Request to manually upload specific invoices to AutoIntegrate."""

    invoice_ids: list[str] = Field(
        ...,
        description="List of Excede invoice IDs (e.g., 'RA100:01')",
        example=["RA170000441:01", "RA190000586:01"]
    )
    config: BatchROConfig = Field(
        ...,
        description="Configuration for processing",
        example={
            "fleet_id": 12,
            "dry_run": False
        }
    )

    class Config:
        json_schema_extra = {
            "example": {
                "invoice_ids": ["RA170000441:01"],
                "config": {
                    "fleet_id": 12,
                    "dry_run": False
                }
            }
        }


class CancelROsRequest(BaseModel):
    """Request to cancel specific repair orders in AutoIntegrate."""

    ro_ids: list[int] = Field(..., description="List of AutoIntegrate repair order IDs")
    reason: str = Field(default="Cancelled via reconciliation", description="Cancellation reason")
    reason_id: int = Field(default=6, description="Cancellation reason ID")


class CancelDuplicatesRequest(BaseModel):
    """Request to cancel active ROs that have paid counterparts."""

    invoice_numbers: list[str] = Field(..., description="List of invoice numbers to process")
    reason: str = Field(default="Duplicate", description="Cancellation reason")
    reason_id: int = Field(default=3, description="Cancellation reason ID (3=Duplicate)")


# ============================================================================
# Status and Result Schemas
# ============================================================================

class InvoiceStatus(str, Enum):
    """Status of an invoice in the sync process."""

    # Excede statuses
    OWED = "owed"  # Outstanding balance in Excede
    PAID = "paid"  # Paid in Excede (not on statement)

    # AutoIntegrate statuses
    NOT_IN_AI = "not_in_ai"  # Not found in AutoIntegrate
    AWAITING_APPROVAL = "awaiting_approval"  # Status 2 in AI
    APPROVED = "approved"  # Status 3+ in AI
    CANCELLED = "cancelled"  # Cancelled status in AI

    # Processing statuses
    NEEDS_UPLOAD = "needs_upload"  # Should be uploaded to AI
    NEEDS_CANCEL = "needs_cancel"  # Should be cancelled in AI
    OK = "ok"  # In sync, no action needed
    ERROR = "error"  # Processing error


class ROAction(str, Enum):
    """Action to take on a repair order."""

    UPLOAD = "upload"  # Create new RO in AI
    CANCEL = "cancel"  # Cancel RO in AI
    SKIP = "skip"  # No action needed
    ERROR = "error"  # Error occurred


class ExcedeInvoiceInfo(BaseModel):
    """Information about an Excede invoice."""

    invoice_id: str = Field(..., description="Excede invoice ID (e.g., 'RA100:01')")
    customer_id: str = Field(..., description="Excede customer ID")
    amount_due: float = Field(..., description="Outstanding balance")
    date_created: Optional[str] = Field(None, description="Invoice creation date")
    date_due: Optional[str] = Field(None, description="Invoice due date")
    description: Optional[str] = Field(None, description="Invoice description")


class AIRepairOrderInfo(BaseModel):
    """Information about an AutoIntegrate repair order."""

    ro_id: Optional[int] = Field(None, description="AutoIntegrate RO ID")
    invoice_number: Optional[str] = Field(None, description="Invoice number")
    status: Optional[int] = Field(None, description="Status code")
    status_name: Optional[str] = Field(None, description="Status name")
    vin: Optional[str] = Field(None, description="Vehicle VIN")
    payable_amount: Optional[float] = Field(None, description="Total amount")
    created_at: Optional[str] = Field(None, description="Creation timestamp")


class InvoiceReconciliation(BaseModel):
    """Reconciliation status for a single invoice."""

    invoice_id: str = Field(..., description="Excede invoice ID")
    excede_info: Optional[ExcedeInvoiceInfo] = Field(None, description="Excede invoice details")
    ai_info: Optional[AIRepairOrderInfo] = Field(None, description="AutoIntegrate RO details")
    status: InvoiceStatus = Field(..., description="Current status")
    action: ROAction = Field(..., description="Recommended action")
    reason: str = Field(..., description="Why this action is recommended")


class CustomerReconciliation(BaseModel):
    """Reconciliation results for a single customer."""

    customer_id: str = Field(..., description="Excede customer ID")
    total_invoices: int = Field(..., description="Total invoices found")
    needs_upload: int = Field(..., description="Count needing upload")
    needs_cancel: int = Field(..., description="Count needing cancellation")
    ok_count: int = Field(..., description="Count already in sync")
    error_count: int = Field(..., description="Count with errors")
    invoices: list[InvoiceReconciliation] = Field(default_factory=list, description="Invoice-level details")
    debug_info: Optional[dict] = Field(default=None, description="Debug information")


# ============================================================================
# Job Management Schemas
# ============================================================================

class JobStatus(str, Enum):
    """Status of a background job."""

    PENDING = "pending"  # Job created but not started
    RUNNING = "running"  # Job currently executing
    COMPLETED = "completed"  # Job finished successfully
    FAILED = "failed"  # Job encountered an error
    CANCELLED = "cancelled"  # Job was cancelled by user


class JobType(str, Enum):
    """Type of background job."""

    SYNC = "sync"  # Sync customers (upload/cancel)
    UPLOAD = "upload"  # Upload invoices only
    CANCEL = "cancel"  # Cancel ROs only
    STATUS_CHECK = "status_check"  # Check status only


class JobProgress(BaseModel):
    """Progress information for a running job."""

    total: int = Field(default=0, description="Total items to process")
    processed: int = Field(default=0, description="Items processed so far")
    succeeded: int = Field(default=0, description="Items processed successfully")
    failed: int = Field(default=0, description="Items that failed")
    skipped: int = Field(default=0, description="Items skipped")


class JobLogEntry(BaseModel):
    """A single log entry from a job."""

    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Log timestamp")
    level: str = Field(default="INFO", description="Log level (INFO, WARNING, ERROR)")
    message: str = Field(..., description="Log message")


class JobInfo(BaseModel):
    """Information about a background job."""

    job_id: str = Field(..., description="Unique job identifier")
    job_type: JobType = Field(..., description="Type of job")
    status: JobStatus = Field(..., description="Current job status")
    progress: JobProgress = Field(default_factory=JobProgress, description="Progress information")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Job creation time")
    started_at: Optional[datetime] = Field(None, description="Job start time")
    completed_at: Optional[datetime] = Field(None, description="Job completion time")
    error: Optional[str] = Field(None, description="Error message if failed")
    request_data: Optional[dict[str, Any]] = Field(None, description="Original request data")


class JobResult(BaseModel):
    """Results from a completed job."""

    job_id: str = Field(..., description="Job identifier")
    status: JobStatus = Field(..., description="Final job status")
    progress: JobProgress = Field(..., description="Final progress counts")
    results: Optional[dict[str, Any] | list[Any]] = Field(None, description="Job-specific results (dict for sync, list for upload/cancel)")
    error: Optional[str] = Field(None, description="Error message if failed")
    duration_seconds: Optional[float] = Field(None, description="Job duration")


# ============================================================================
# Response Schemas
# ============================================================================

class GetCustomerInvoicesResponse(BaseModel):
    """Response for getting customer invoices."""

    customer_id: str = Field(..., description="Excede customer ID")
    total_balance: float = Field(..., description="Total outstanding balance")
    invoice_count: int = Field(..., description="Number of invoices")
    invoices: list[ExcedeInvoiceInfo] = Field(default_factory=list, description="Invoice details")
    cutoff_date: datetime = Field(..., description="Statement cutoff date used")


class StartJobResponse(BaseModel):
    """Response when starting a background job."""

    job_id: str = Field(..., description="Job identifier for tracking")
    status: JobStatus = Field(..., description="Initial job status")
    message: str = Field(..., description="Human-readable status message")


class ReconciliationResponse(BaseModel):
    """Response for reconciliation check."""

    customers: list[CustomerReconciliation] = Field(..., description="Per-customer reconciliation results")
    summary: dict[str, int] = Field(..., description="Overall summary counts")

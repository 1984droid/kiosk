"""
DTOs for Customer Deduplication System

This module provides schemas for identifying and merging duplicate customer records.
"""
from __future__ import annotations

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from enum import Enum


class DedupeDecision(str, Enum):
    """Decision status for a cluster."""
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    SKIPPED = "skipped"


class BlockingStrategy(str, Enum):
    """Blocking strategies for candidate pair generation."""
    EMAIL_EXACT = "email_exact"
    PHONE_EXACT = "phone_exact"
    ORG_DOMAIN = "org_domain"
    ZIP_HOUSE = "zip_house"
    NAMEKEY_ZIP = "namekey_zip"


# ==================== Request DTOs ====================

class DedupeAnalysisRequest(BaseModel):
    """Request to run deduplication analysis."""
    branch_ids: Optional[List[str]] = Field(None, description="Limit to specific branches (default: all)")
    min_score: float = Field(0.93, ge=0.0, le=1.0, description="Minimum score threshold for review")
    auto_merge_threshold: float = Field(0.99, ge=0.0, le=1.0, description="Auto-approve threshold")
    blocking_strategies: List[BlockingStrategy] = Field(
        [BlockingStrategy.EMAIL_EXACT, BlockingStrategy.PHONE_EXACT, BlockingStrategy.ORG_DOMAIN],
        description="Blocking strategies to use"
    )
    use_cached: bool = Field(True, description="Use cached customer data if available")


class ClusterDecisionRequest(BaseModel):
    """Request to approve/reject a cluster."""
    decision: DedupeDecision = Field(..., description="Decision for this cluster")
    canonical_id: Optional[str] = Field(None, description="Override canonical customer ID")
    notes: Optional[str] = Field(None, description="Optional notes about decision")


class MergeExecutionRequest(BaseModel):
    """Request to execute approved merges."""
    cluster_ids: List[str] = Field(..., description="Cluster IDs to merge")
    dry_run: bool = Field(True, description="If true, preview changes without executing")
    transfer_vehicles: bool = Field(True, description="Transfer vehicles to canonical customer")
    deactivate_duplicates: bool = Field(True, description="Deactivate duplicate customers after merge")


# ==================== Core Data DTOs ====================

class NormalizedCustomer(BaseModel):
    """Normalized customer record for matching."""
    id: str = Field(..., description="Customer ID")
    name_raw: Optional[str] = Field(None, description="Original company name")
    name_norm: Optional[str] = Field(None, description="Normalized company name")

    # Contact channels
    emails: List[str] = Field(default_factory=list, description="All email addresses")
    phones: List[str] = Field(default_factory=list, description="All phone numbers")

    # Address
    addr1: Optional[str] = None
    addr2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    zip: Optional[str] = None

    # Billing address
    bill_addr1: Optional[str] = None
    bill_city: Optional[str] = None
    bill_state: Optional[str] = None
    bill_zip: Optional[str] = None

    # Metadata
    branch_id: Optional[str] = None
    active: bool = True
    date_created: Optional[datetime] = None
    date_modified: Optional[datetime] = None


class MatchFeatures(BaseModel):
    """Feature scores for a candidate pair."""
    # Exact matches
    phone_exact_any: bool = Field(False, description="Any phone number exact match")
    email_exact_any: bool = Field(False, description="Any email address exact match")
    org_domain_exact: bool = Field(False, description="Organization email domain match")
    address_full_exact: bool = Field(False, description="Full address exact match")
    house_zip_both: bool = Field(False, description="House number + ZIP match")

    # Similarity scores
    name_similarity: float = Field(0.0, ge=0.0, le=1.0, description="Name similarity (Damerau-Levenshtein)")

    # Multi-channel agreement
    channels_agree_2plus: bool = Field(False, description="2+ channels agree")
    all_channels_differ: bool = Field(False, description="All channels differ (negative signal)")

    # Contact-based features
    contact_email_match: bool = Field(False, description="Contact email matches")
    contact_phone_match: bool = Field(False, description="Contact phone matches")

    # Computed score
    total_score: float = Field(0.0, ge=0.0, le=1.0, description="Weighted total score")
    reasons: List[str] = Field(default_factory=list, description="Why these records matched")


class CustomerPair(BaseModel):
    """Scored candidate pair of customers."""
    id: str = Field(..., description="Unique pair ID (id1:id2)")
    customer_id_1: str = Field(..., description="First customer ID")
    customer_id_2: str = Field(..., description="Second customer ID")
    customer_name_1: str = Field(..., description="First customer name")
    customer_name_2: str = Field(..., description="Second customer name")

    score: float = Field(..., ge=0.0, le=1.0, description="Match confidence score")
    features: MatchFeatures = Field(..., description="Feature breakdown")

    auto_merge: bool = Field(False, description="Exceeds auto-merge threshold")
    created_at: datetime = Field(default_factory=datetime.utcnow)


class DuplicateCluster(BaseModel):
    """Cluster of duplicate customers."""
    id: str = Field(..., description="Unique cluster ID")
    customer_ids: List[str] = Field(..., description="All customer IDs in cluster")
    canonical_id: str = Field(..., description="Canonical (primary) customer ID")

    customers: List[NormalizedCustomer] = Field(..., description="Full customer records")
    pairs: List[CustomerPair] = Field(..., description="All pairs in this cluster")

    max_score: float = Field(..., ge=0.0, le=1.0, description="Highest pair score in cluster")
    avg_score: float = Field(..., ge=0.0, le=1.0, description="Average pair score in cluster")

    decision: DedupeDecision = Field(DedupeDecision.PENDING, description="Review decision")
    decided_by: Optional[str] = Field(None, description="User who made decision")
    decided_at: Optional[datetime] = Field(None, description="When decision was made")
    notes: Optional[str] = Field(None, description="Decision notes")

    created_at: datetime = Field(default_factory=datetime.utcnow)


class MergePreview(BaseModel):
    """Preview of merge operation."""
    cluster_id: str = Field(..., description="Cluster being merged")
    canonical_id: str = Field(..., description="Target customer ID")
    duplicate_ids: List[str] = Field(..., description="Customers being merged into canonical")

    # Changes to canonical customer
    canonical_updates: Dict[str, Any] = Field(..., description="Fields to update on canonical")

    # Contacts to create
    contacts_to_create: List[Dict[str, Any]] = Field(..., description="New contacts from duplicates")

    # Vehicles to transfer
    vehicles_to_transfer: List[Dict[str, str]] = Field(..., description="Vehicles moving to canonical")

    # Customers to deactivate
    customers_to_deactivate: List[str] = Field(..., description="Duplicate customer IDs to deactivate")

    estimated_api_calls: int = Field(..., description="Number of API calls needed")


class MergeResult(BaseModel):
    """Result of merge execution."""
    cluster_id: str = Field(..., description="Cluster that was merged")
    canonical_id: str = Field(..., description="Canonical customer ID")

    success: bool = Field(..., description="Overall success status")
    dry_run: bool = Field(..., description="Was this a dry run?")

    # Execution results
    canonical_updated: bool = False
    contacts_created: int = 0
    vehicles_transferred: int = 0
    customers_deactivated: int = 0

    errors: List[str] = Field(default_factory=list, description="Any errors encountered")
    warnings: List[str] = Field(default_factory=list, description="Any warnings")

    executed_at: datetime = Field(default_factory=datetime.utcnow)


# ==================== Response DTOs ====================

class DedupeAnalysisResponse(BaseModel):
    """Response from deduplication analysis."""
    run_id: str = Field(..., description="Unique analysis run ID")

    customers_analyzed: int = Field(..., description="Total customers analyzed")
    pairs_generated: int = Field(..., description="Candidate pairs generated")
    clusters_found: int = Field(..., description="Duplicate clusters identified")

    auto_merge_count: int = Field(0, description="Clusters exceeding auto-merge threshold")
    review_required_count: int = Field(..., description="Clusters requiring review")

    statistics: Dict[str, Any] = Field(..., description="Additional statistics")

    created_at: datetime = Field(default_factory=datetime.utcnow)
    cache_used: bool = Field(False, description="Was cached data used?")


class ClusterListResponse(BaseModel):
    """Response listing clusters."""
    total_clusters: int = Field(..., description="Total clusters available")
    clusters: List[DuplicateCluster] = Field(..., description="Cluster list")

    # Filters applied
    decision_filter: Optional[DedupeDecision] = None
    min_score_filter: Optional[float] = None
    branch_filter: Optional[List[str]] = None


class DedupeStatistics(BaseModel):
    """Overall deduplication statistics."""
    total_customers: int
    total_pairs: int
    total_clusters: int

    # Decision breakdown
    pending_count: int
    approved_count: int
    rejected_count: int
    skipped_count: int

    # Score distribution
    auto_merge_eligible: int
    high_confidence: int  # 0.95-0.99
    medium_confidence: int  # 0.90-0.95
    low_confidence: int  # < 0.90

    # Last run info
    last_analysis_run: Optional[datetime] = None
    last_merge_execution: Optional[datetime] = None

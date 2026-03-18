"""
Customer Deduplication API Routes

REST API for identifying and merging duplicate customer records.

🔒 PROTECTED ROUTES - Require admin permissions
"""
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import JSONResponse

from app.deps import get_excede_gateway
from app.infrastructure.excede_client import ExcedeGateway
from app.services.customer_dedupe_service import CustomerDedupeService
from app.schemas.customer_dedupe import (
    DedupeAnalysisRequest,
    DedupeAnalysisResponse,
    ClusterListResponse,
    DuplicateCluster,
    ClusterDecisionRequest,
    MergePreview,
    DedupeStatistics,
    DedupeDecision,
)
from app.core.permissions import require_permission, get_current_user
from app.core.api_keys import Permission

router = APIRouter(prefix="/customer-dedupe", tags=["Customer Deduplication"])

# Service instance (singleton per worker)
_service_instance: Optional[CustomerDedupeService] = None


def get_dedupe_service(gateway: ExcedeGateway = Depends(get_excede_gateway)) -> CustomerDedupeService:
    """Get or create deduplication service instance."""
    import traceback
    import logging
    logger = logging.getLogger(__name__)

    try:
        global _service_instance
        logger.info("get_dedupe_service called")
        if _service_instance is None:
            logger.info("Creating new CustomerDedupeService instance")
            _service_instance = CustomerDedupeService(gateway)
            logger.info("CustomerDedupeService instance created successfully")
        else:
            logger.info("Reusing existing CustomerDedupeService instance")
        return _service_instance
    except Exception as e:
        logger.error(f"FATAL ERROR in get_dedupe_service: {e}")
        traceback.print_exc()
        raise


@router.post("/analyze", response_model=DedupeAnalysisResponse)
def analyze_duplicates(
    request: DedupeAnalysisRequest,
    service: CustomerDedupeService = Depends(get_dedupe_service),
    user: dict = Depends(require_permission(Permission.DEDUPE_ANALYZE)),
) -> DedupeAnalysisResponse:
    """
    Run deduplication analysis on customer records.

    **Process:**
    1. Fetches customer records from Excede API
    2. Normalizes data (phone, email, address)
    3. Generates candidate pairs using blocking strategies
    4. Scores pairs using weighted features (16+ features)
    5. Builds clusters of connected duplicates
    6. Returns analysis summary

    **Blocking Strategies:**
    - `email_exact`: Match records with same email
    - `phone_exact`: Match records with same phone
    - `org_domain`: Match records with same email domain
    - `zip_house`: Match records with same ZIP + house number
    - `namekey_zip`: Match records with similar name + ZIP

    **Feature Scoring:**
    Uses calibrated weights for features like:
    - Phone exact match: 3.50
    - Email exact match: 3.20
    - Name similarity: 1.80 (Damerau-Levenshtein)
    - Address match: 2.00
    - Multi-channel agreement: 1.00

    **Returns:**
    - Analysis summary with cluster count
    - Statistics about pairs and scores
    - Auto-merge recommendations
    """
    import logging
    import traceback
    logger = logging.getLogger(__name__)

    try:
        logger.info(f"analyze_duplicates endpoint called with request: {request}")
        logger.info(f"Service instance: {service}")
        logger.info(f"User: {user}")
        logger.info("Calling service.run_analysis...")
        result = service.run_analysis(request)
        logger.info(f"Analysis completed successfully: {result.customers_analyzed} customers, {result.clusters_found} clusters")
        return result
    except Exception as e:
        logger.error(f"FATAL ERROR in analyze_duplicates: {e}")
        traceback.print_exc()  # Print full error to console
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("/clusters", response_model=ClusterListResponse)
def get_clusters(
    decision: Optional[DedupeDecision] = Query(None, description="Filter by decision status"),
    min_score: Optional[float] = Query(None, ge=0.0, le=1.0, description="Minimum score threshold"),
    branch_ids: Optional[List[str]] = Query(None, description="Filter by branch IDs"),
    service: CustomerDedupeService = Depends(get_dedupe_service),
    user: dict = Depends(require_permission(Permission.DEDUPE_VIEW)),
) -> ClusterListResponse:
    """
    Get list of duplicate clusters with optional filtering.

    **Filters:**
    - `decision`: Show only pending/approved/rejected/skipped clusters
    - `min_score`: Minimum match confidence score (0.0-1.0)
    - `branch_ids`: Limit to specific branches

    **Response includes:**
    - Full customer records in each cluster
    - All pairwise match scores
    - Match reasons (why records matched)
    - Decision status and history

    **Use cases:**
    - Review pending clusters requiring approval
    - Export approved clusters for execution
    - Audit rejected clusters
    """
    try:
        return service.get_clusters(
            decision_filter=decision,
            min_score=min_score,
            branch_ids=branch_ids,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve clusters: {str(e)}")


@router.get("/clusters/{cluster_id}", response_model=DuplicateCluster)
def get_cluster_detail(
    cluster_id: str,
    service: CustomerDedupeService = Depends(get_dedupe_service),
    user: dict = Depends(require_permission(Permission.DEDUPE_VIEW)),
) -> DuplicateCluster:
    """
    Get detailed information about a specific cluster.

    **Returns:**
    - All customer records in cluster
    - All pairwise match scores and features
    - Decision history
    - Match indicators (what fields matched)

    **Useful for:**
    - Detailed review before approving
    - Understanding why records were matched
    - Debugging scoring issues
    """
    cluster = service.get_cluster_by_id(cluster_id)
    if not cluster:
        raise HTTPException(status_code=404, detail=f"Cluster {cluster_id} not found")
    return cluster


@router.put("/clusters/{cluster_id}/decision", response_model=DuplicateCluster)
def update_cluster_decision(
    cluster_id: str,
    request: ClusterDecisionRequest,
    service: CustomerDedupeService = Depends(get_dedupe_service),
    user: dict = Depends(require_permission(Permission.DEDUPE_APPROVE)),
) -> DuplicateCluster:
    """
    Update decision for a cluster (approve/reject/skip).

    **Decisions:**
    - `approved`: Cluster will be merged when executing
    - `rejected`: Cluster is not a true duplicate (ignore)
    - `skipped`: Defer decision for later review
    - `pending`: Reset to pending status

    **Optional:**
    - Override canonical customer selection
    - Add notes explaining decision

    **Notes:**
    - Only approved clusters will be merged
    - Decision history is tracked
    - Can be changed before execution
    """
    try:
        return service.update_cluster_decision(
            cluster_id=cluster_id,
            decision=request.decision,
            canonical_id=request.canonical_id,
            notes=request.notes,
            decided_by="api_user",  # TODO: Get from auth context
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update decision: {str(e)}")


@router.get("/clusters/{cluster_id}/preview", response_model=MergePreview)
def preview_merge(
    cluster_id: str,
    service: CustomerDedupeService = Depends(get_dedupe_service),
    user: dict = Depends(require_permission(Permission.DEDUPE_VIEW)),
) -> MergePreview:
    """
    Preview merge operation without executing.

    **Shows what would happen:**
    - Which fields will be updated on canonical customer
    - What contacts will be created from duplicates
    - Which vehicles will be transferred
    - Which customers will be deactivated
    - Estimated API call count

    **Merge Strategy:**
    - Only fills empty fields on canonical (preserves existing data)
    - Creates contacts from duplicate customer data
    - Uses old customer name as contact name
    - Transfers vehicle ownership automatically
    - Deactivates duplicate customers

    **Use before execution to:**
    - Verify merge logic
    - Identify potential issues
    - Estimate execution time
    """
    try:
        return service.preview_merge(cluster_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate preview: {str(e)}")


@router.get("/debug/customers", response_model=dict)
def debug_customers(
    limit: int = Query(10, description="Number of customers to return"),
    service: CustomerDedupeService = Depends(get_dedupe_service),
    user: dict = Depends(require_permission(Permission.DEDUPE_VIEW)),
) -> dict:
    """Debug endpoint to see normalized customer data."""
    import logging
    logger = logging.getLogger(__name__)

    try:
        # Fetch and normalize a few customers
        from app.schemas.customer_dedupe import DedupeAnalysisRequest
        request = DedupeAnalysisRequest(use_cached=False)

        # Access the private method for debugging
        customers = service._fetch_and_normalize_customers(
            branch_ids=request.branch_ids,
            use_cached=request.use_cached
        )

        # Return first N customers with their data
        sample = customers[:limit]
        return {
            "total_customers": len(customers),
            "sample_size": len(sample),
            "sample": [
                {
                    "id": c.id,
                    "name": c.name_raw,
                    "emails": c.emails,
                    "phones": c.phones,
                    "branch_id": c.branch_id,
                }
                for c in sample
            ]
        }
    except Exception as e:
        import traceback
        logger.error(f"Debug endpoint error: {e}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/statistics", response_model=DedupeStatistics)
def get_statistics(
    service: CustomerDedupeService = Depends(get_dedupe_service),
    user: dict = Depends(require_permission(Permission.DEDUPE_VIEW)),
) -> DedupeStatistics:
    """
    Get overall deduplication statistics.

    **Includes:**
    - Total customers, pairs, clusters analyzed
    - Decision breakdown (pending/approved/rejected)
    - Score distribution (auto-merge eligible, high/medium/low confidence)
    - Last analysis and merge execution timestamps

    **Useful for:**
    - Dashboard summary widgets
    - Progress tracking
    - Quality metrics
    """
    try:
        return service.get_statistics()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve statistics: {str(e)}")


@router.post("/execute-merges")
def execute_merges(
    service: CustomerDedupeService = Depends(get_dedupe_service),
) -> JSONResponse:
    """
    Execute approved merges (PLACEHOLDER).

    **Note:** Full merge execution will be implemented in Phase 2.

    Will include:
    - Update canonical customer records
    - Create contacts from duplicates
    - Transfer vehicle ownership
    - Deactivate duplicate customers
    - Transaction rollback on error

    **Safety:**
    - Dry-run mode available for testing
    - All changes logged
    - Reversible with backup data
    """
    return JSONResponse(
        status_code=501,
        content={
            "message": "Merge execution coming in Phase 2",
            "status": "not_implemented",
        }
    )


@router.delete("/clusters/{cluster_id}")
def delete_cluster(
    cluster_id: str,
    service: CustomerDedupeService = Depends(get_dedupe_service),
    user: dict = Depends(require_permission(Permission.DEDUPE_APPROVE)),
) -> JSONResponse:
    """
    Delete a cluster (remove from review list).

    **Use cases:**
    - Remove false positive clusters
    - Clean up after analysis
    - Reset specific clusters

    **Note:** Does not affect customer records, only the dedup analysis.
    """
    success = service.delete_cluster(cluster_id)
    if not success:
        raise HTTPException(status_code=404, detail=f"Cluster {cluster_id} not found")

    return JSONResponse(
        status_code=200,
        content={"message": f"Cluster {cluster_id} deleted", "status": "success"}
    )

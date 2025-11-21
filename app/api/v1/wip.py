# app/api/v1/wip.py
"""
WIP (Work In Progress) Report API

Endpoints for generating and managing WIP reports.

This module provides:
- WIP data retrieval (JSON)
- WIP statistics by branch
- PDF generation and download
- Email delivery of WIP reports
"""

from fastapi import APIRouter, Depends, Query, BackgroundTasks
from fastapi.responses import FileResponse, JSONResponse
from typing import Any
from pathlib import Path
from datetime import datetime

from app.core.security import get_api_key
from app.core.config import get_api_settings
from app.deps import get_wip_service
from app.services.wip_service import WIPService
from app.services.pdf_generator import PDFGenerator
from app.services.email_service import EmailService

# Router without API key requirement for public endpoints
router = APIRouter(
    responses={
        500: {"description": "Internal server error"},
    }
)


@router.get(
    "/data",
    response_model=list[dict[str, Any]],
    summary="Get WIP data for all open service orders",
    dependencies=[Depends(get_api_key)],
)
def get_wip_data(
    branch_id: str | None = Query(default=None, description="Filter by branch ID"),
    limit: int = Query(default=500, ge=1, le=10000, description="Max results per page (ignored if fetch_all=True)"),
    fetch_all: bool = Query(default=True, description="Fetch ALL open orders using pagination (recommended)"),
    accurate_tech_counts: bool = Query(
        default=False,
        description="Fetch items to get accurate tech counts (slower)",
    ),
    wip_service: WIPService = Depends(get_wip_service),
) -> list[dict[str, Any]]:
    """
    Get WIP data in format compatible with PDF/CSV generation

    Returns service order data in the format expected by CreatePDFs:
    - Id, DateCreate, DaysSinceUpdate, FleetUntId, Vin, CusName
    - HrsActual, HrsFlat, UniqueEmpIdLbr, AmtSubtotal, AmtParts, AmtLabor
    - BrnId, DateInvoice, SlsTypId

    **fetch_all**: When True (default), automatically fetches ALL open orders
    across multiple API calls. This ensures you get complete data.

    **accurate_tech_counts**: When True, fetches items for each order to count
    unique techs (slower but more accurate).
    """
    if accurate_tech_counts:
        return wip_service.fetch_with_accurate_tech_counts(
            branch_id=branch_id,
            limit=limit,
            fetch_all=fetch_all,
        )
    else:
        return wip_service.fetch_open_orders_summary(
            branch_id=branch_id,
            limit=limit,
            fetch_all=fetch_all,
        )


@router.get(
    "/stats",
    summary="Get WIP statistics by branch",
    dependencies=[Depends(get_api_key)],
)
def get_wip_stats(
    branch_id: str | None = Query(default=None, description="Filter by branch ID"),
    limit: int = Query(default=500, ge=1, le=10000, description="Max results per page (ignored if fetch_all=True)"),
    fetch_all: bool = Query(default=True, description="Fetch ALL open orders using pagination (recommended)"),
    wip_service: WIPService = Depends(get_wip_service),
) -> dict[str, str]:
    """
    Get formatted statistics for WIP reports

    Returns dict mapping branch_id -> statistics text
    Includes an "all" key for overall statistics
    """
    rows = wip_service.fetch_open_orders_summary(
        branch_id=branch_id,
        limit=limit,
        fetch_all=fetch_all,
    )

    df = wip_service.transform_to_dataframe(rows)
    return wip_service.generate_branch_stats(df)


@router.api_route(
    "/generate",
    methods=["GET", "POST"],
    summary="Generate WIP PDFs and optionally email them",
    response_model=dict[str, Any],
)
async def generate_wip_reports(
    background_tasks: BackgroundTasks,
    branch_ids: list[str] | None = Query(
        default=None,
        description="Branch IDs to generate (e.g., ['140', '170']). Leave empty for all branches.",
        example=["140", "170"]
    ),
    email_to: str | None = Query(
        default=None,
        description="Email address(es) to send to (comma or semicolon separated)",
        example="manager@company.com;team@company.com"
    ),
    include_stats: bool = Query(default=True, description="Include statistics in email body"),
    consolidate: bool = Query(default=True, description="Consolidate multiple PDFs into one email"),
    dry_run: bool = Query(default=False, description="Generate PDFs but don't send emails (testing mode)"),
    limit: int = Query(default=500, ge=1, le=10000, description="Max results per page (ignored if fetch_all=True)"),
    fetch_all: bool = Query(default=True, description="Fetch ALL open orders using pagination (recommended)"),
    wip_service: WIPService = Depends(get_wip_service),
) -> dict[str, Any]:
    """
    Generate WIP PDF reports for specified branches

    **Examples:**

    Generate for all branches, just get file paths:
    ```
    POST /api/v1/wip/generate
    ```

    Generate for specific branches and email:
    ```
    POST /api/v1/wip/generate?branch_ids=140&branch_ids=170&email_to=manager@company.com
    ```

    Generate for all branches and email to multiple recipients:
    ```
    POST /api/v1/wip/generate?email_to=manager@company.com;team@company.com
    ```

    Test mode (generate but don't send):
    ```
    POST /api/v1/wip/generate?email_to=test@company.com&dry_run=true
    ```

    **Response includes:**
    - `generated_pdfs`: Dict of branch_id -> absolute file path
    - `timestamp`: When PDFs were generated
    - `branch_count`: Number of PDFs generated
    - `email_status`: List of email send results (if emailing)
    """
    settings = get_api_settings()

    # Fetch WIP data
    rows = wip_service.fetch_open_orders_summary(limit=limit, fetch_all=fetch_all)
    df = wip_service.transform_to_dataframe(rows)

    # Generate branch statistics
    branch_stats = wip_service.generate_branch_stats(df)

    # Create output directory with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_dir = Path(settings.wip_output_directory)
    output_dir = base_dir / timestamp
    output_dir.mkdir(parents=True, exist_ok=True)

    # Generate PDFs
    pdf_gen = PDFGenerator(
        prepared_by=settings.wip_prepared_by,
    )

    pdf_paths = pdf_gen.generate_pdfs_for_branches(
        output_dir=output_dir,
        df=df,
        branches=branch_ids,
        exclude_dated=True,
    )

    result = {
        "generated_pdfs": {
            brn: str(path.absolute()) for brn, path in pdf_paths.items()
        },
        "timestamp": timestamp,
        "branch_count": len(pdf_paths),
    }

    # Handle emailing if requested
    if email_to and not dry_run:
        email_service = EmailService(
            sender_name=settings.wip_sender_name,
        )

        # Parse email addresses
        recipients = []
        for sep in (";", ","):
            if sep in email_to:
                recipients = [addr.strip() for addr in email_to.split(sep) if addr.strip()]
                break
        if not recipients:
            recipients = [email_to.strip()]

        # Build branch_emails dict (all branches go to same recipients)
        branch_emails = {brn: recipients for brn in pdf_paths.keys()}

        # Send emails in background
        email_results = email_service.send_wip_reports(
            pdf_paths=pdf_paths,
            branch_emails=branch_emails,
            branch_stats=branch_stats if include_stats else None,
            subject_template=settings.wip_subject_template,
            body_template=settings.wip_body_template,
            consolidate=consolidate,
            include_stats=include_stats,
            dry_run=False,
        )

        result["email_status"] = email_results
    elif email_to and dry_run:
        result["email_status"] = "dry_run"

    return result


@router.get(
    "/download/{branch_id}",
    summary="Download WIP PDF for a specific branch",
    response_class=FileResponse,
)
async def download_wip_pdf(
    branch_id: str,
    limit: int = Query(default=500, ge=1, le=10000, description="Max results per page (ignored if fetch_all=True)"),
    fetch_all: bool = Query(default=True, description="Fetch ALL open orders using pagination (recommended)"),
    wip_service: WIPService = Depends(get_wip_service),
):
    """
    Generate and download a WIP PDF for a specific branch
    """
    settings = get_api_settings()

    # Fetch WIP data for this branch
    rows = wip_service.fetch_open_orders_summary(
        branch_id=branch_id,
        limit=limit,
        fetch_all=fetch_all,
    )

    if not rows:
        return JSONResponse(
            status_code=404,
            content={"detail": f"No WIP data found for branch {branch_id}"}
        )

    df = wip_service.transform_to_dataframe(rows)

    # Create temporary output directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_dir = Path(settings.wip_output_directory)
    output_dir = base_dir / f"temp_{timestamp}"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Generate PDF
    pdf_gen = PDFGenerator(
        prepared_by=settings.wip_prepared_by,
    )

    pdf_path = output_dir / f"WIP_Branch_{branch_id}_{timestamp}.pdf"
    pdf_gen.generate_pdf(
        output_path=pdf_path,
        branch_id=int(branch_id),
        df=df,
    )

    return FileResponse(
        path=pdf_path,
        filename=f"WIP_Branch_{branch_id}_{timestamp}.pdf",
        media_type="application/pdf",
    )

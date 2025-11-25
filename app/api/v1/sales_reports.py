# app/api/v1/sales_reports.py
"""
API endpoints for sales report generation.
"""
from __future__ import annotations

import logging
from datetime import datetime
from pathlib import Path
from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, BackgroundTasks

from app.deps import get_sales_report_service
from app.schemas.sales_report import (
    SalesReportRequest,
    SalesReportResponse,
    SalesBySalesmanRow,
    SalesByCustomerRow,
)
from app.services.sales_report_service import SalesReportService
from app.services.file_promotion_service import FilePromotionService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/reports/sales", tags=["Sales Reports"])


@router.post("/salesman", response_model=SalesReportResponse)
async def generate_sales_by_salesman_report(
    request: SalesReportRequest,
    background_tasks: BackgroundTasks,
    service: SalesReportService = Depends(get_sales_report_service),
) -> SalesReportResponse:
    """
    Generate sales-by-salesman report with commission calculations.

    The report:
    - Aggregates sales by employee and month
    - Buckets revenue by branch (201 vs other) and type (parts vs labor)
    - Calculates commission based on role rules
    - Applies role-based masking to hide irrelevant fields
    - Exports to CSV with .pending extension (if enabled)

    Example request:
    ```json
    {
        "start_date": "2024-01-01T00:00:00",
        "end_date": "2024-12-31T23:59:59",
        "branch_201": "201",
        "roles": [612, 620, 626, 631],
        "posted_only": true,
        "output_format": "csv",
        "use_pending": true,
        "auto_promote": false
    }
    ```
    """
    try:
        logger.info(f"Generating sales-by-salesman report: {request.start_date} to {request.end_date}")

        # Generate report data
        rows = service.generate_sales_by_salesman(request)

        if not rows:
            return SalesReportResponse(
                report_type="salesman",
                period_start=request.start_date.strftime('%Y-%m-%d'),
                period_end=request.end_date.strftime('%Y-%m-%d'),
                employee_count=0,
                row_count=0,
                errors=["No data found for the specified period"]
            )

        # Determine output path
        output_dir = Path("reports/sales_by_salesman")
        output_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"sales_by_salesman_{request.start_date:%Y%m%d}-{request.end_date:%Y%m%d}_{timestamp}.csv"
        output_path = output_dir / filename

        # Export to CSV
        written_path = service.export_to_csv(
            rows=rows,
            output_path=output_path,
            use_pending=request.use_pending,
            facts_only=True  # Apply role-based masking
        )

        # Auto-promote if requested
        promoted = False
        if request.use_pending and request.auto_promote:
            promoter = FilePromotionService()
            try:
                promoter.promote_file(written_path)
                promoted = True
                logger.info(f"Auto-promoted {written_path} to final file")
            except Exception as e:
                logger.error(f"Failed to auto-promote file: {e}")

        # Count unique employees
        unique_emps = len(set(row.emp_id for row in rows))

        return SalesReportResponse(
            report_type="salesman",
            period_start=request.start_date.strftime('%Y-%m-%d'),
            period_end=request.end_date.strftime('%Y-%m-%d'),
            employee_count=unique_emps,
            row_count=len(rows),
            output_path=str(written_path),
            promoted=promoted,
        )

    except Exception as e:
        logger.error(f"Failed to generate sales-by-salesman report: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate sales report: {str(e)}"
        )


@router.post("/salesman/data", response_model=List[SalesBySalesmanRow])
async def get_sales_by_salesman_data(
    request: SalesReportRequest,
    service: SalesReportService = Depends(get_sales_report_service),
) -> List[SalesBySalesmanRow]:
    """
    Get sales-by-salesman data without exporting to file.
    Returns JSON array of report rows.
    """
    try:
        rows = service.generate_sales_by_salesman(request)

        # Apply role-based masking
        masked_rows = [row.mask_by_role() for row in rows]

        return masked_rows
    except Exception as e:
        logger.error(f"Failed to get sales-by-salesman data: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get sales data: {str(e)}"
        )


@router.post("/customer", response_model=SalesReportResponse)
async def generate_sales_by_customer_report(
    request: SalesReportRequest,
    service: SalesReportService = Depends(get_sales_report_service),
) -> SalesReportResponse:
    """
    Generate sales-by-customer report (detailed breakdown per customer per employee).

    Similar to salesman report but with customer-level detail.
    """
    try:
        logger.info(f"Generating sales-by-customer report: {request.start_date} to {request.end_date}")

        rows = service.generate_sales_by_customer(request)

        if not rows:
            return SalesReportResponse(
                report_type="customer",
                period_start=request.start_date.strftime('%Y-%m-%d'),
                period_end=request.end_date.strftime('%Y-%m-%d'),
                employee_count=0,
                row_count=0,
                errors=["No data found for the specified period"]
            )

        # Export to CSV
        output_dir = Path("reports/sales_by_customer")
        output_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"sales_by_customer_{request.start_date:%Y%m%d}-{request.end_date:%Y%m%d}_{timestamp}.csv"
        output_path = output_dir / filename

        written_path = service.export_customer_to_csv(
            rows=rows,
            output_path=output_path,
            use_pending=request.use_pending,
        )

        promoted = False
        if request.use_pending and request.auto_promote:
            promoter = FilePromotionService()
            try:
                promoter.promote_file(written_path)
                promoted = True
            except Exception as e:
                logger.error(f"Failed to auto-promote file: {e}")

        unique_emps = len(set(row.emp_id for row in rows))

        return SalesReportResponse(
            report_type="customer",
            period_start=request.start_date.strftime('%Y-%m-%d'),
            period_end=request.end_date.strftime('%Y-%m-%d'),
            employee_count=unique_emps,
            row_count=len(rows),
            output_path=str(written_path),
            promoted=promoted,
        )

    except Exception as e:
        logger.error(f"Failed to generate sales-by-customer report: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate sales report: {str(e)}"
        )


@router.post("/promote/{filename}")
async def promote_pending_report(
    filename: str,
    folder: str = Query(default="reports", description="Base folder to search for pending files"),
) -> dict:
    """
    Promote a .pending file to its final name (atomic replacement).

    This endpoint mimics the PowerShell promote_pending.ps1 script.
    """
    try:
        promoter = FilePromotionService()
        base_path = Path(folder)

        # Find the pending file
        pending_files = list(base_path.rglob(f"{filename}.pending"))

        if not pending_files:
            raise HTTPException(
                status_code=404,
                detail=f"Pending file {filename}.pending not found in {folder}"
            )

        promoted_files = []
        for pending_path in pending_files:
            final_path = promoter.promote_file(pending_path)
            promoted_files.append({
                "pending": str(pending_path),
                "final": str(final_path)
            })

        return {
            "success": True,
            "promoted_count": len(promoted_files),
            "files": promoted_files
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to promote file {filename}: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to promote file: {str(e)}"
        )


@router.get("/pending")
async def list_pending_reports(
    folder: str = Query(default="reports", description="Base folder to search"),
) -> dict:
    """
    List all .pending report files waiting to be promoted.
    """
    try:
        base_path = Path(folder)
        if not base_path.exists():
            return {"pending_files": []}

        pending_files = []
        for pending_path in base_path.rglob("*.pending"):
            stat = pending_path.stat()
            pending_files.append({
                "path": str(pending_path),
                "name": pending_path.name,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
            })

        return {
            "folder": str(base_path),
            "count": len(pending_files),
            "pending_files": pending_files
        }

    except Exception as e:
        logger.error(f"Failed to list pending files: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to list pending files: {str(e)}"
        )

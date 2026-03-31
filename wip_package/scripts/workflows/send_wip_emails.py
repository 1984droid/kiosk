#!/usr/bin/env python3
"""
WIP Email Sender CLI

Command-line tool to generate and send WIP reports.
Uses the ExcedeBackend services directly (no API calls needed).

Usage:
    python scripts/send_wip_emails.py --all
    python scripts/send_wip_emails.py --branches 140,170,190
    python scripts/send_wip_emails.py --all --dry-run
"""

import argparse
import json
import sys
import time
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.core.config import get_api_settings
from app.services.email_service import EmailService
from app.services.pdf_generator import PDFGenerator


def log(msg: str) -> None:
    """Print timestamped log message"""
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def load_branch_emails(mapping_file: Path | None = None) -> dict[int, list[str]]:
    """Load branch email mapping from JSON/YAML file"""
    if not mapping_file or not mapping_file.exists():
        return {}

    try:
        if mapping_file.suffix.lower() in {".yaml", ".yml"}:
            import yaml
            with open(mapping_file) as f:
                data = yaml.safe_load(f) or {}
        else:
            with open(mapping_file) as f:
                data = json.load(f)

        # Convert keys to ints and normalize emails
        result = {}
        for k, v in data.items():
            brn = int(k)
            if isinstance(v, list):
                result[brn] = v
            else:
                result[brn] = [v] if v else []

        return result

    except Exception as e:
        log(f"ERROR loading email mapping: {e}")
        return {}


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate and send WIP reports"
    )

    target = parser.add_mutually_exclusive_group()
    target.add_argument(
        "--branches",
        help="Comma-separated branch IDs (e.g., 140,170,190)",
    )
    target.add_argument(
        "--all",
        action="store_true",
        help="Process all branches with open service orders",
    )

    parser.add_argument(
        "--mapping",
        type=Path,
        default=Path("branch_emails.json"),
        help="Path to branch email mapping file (default: branch_emails.json)",
    )

    parser.add_argument(
        "--to",
        help="Override recipients for all branches (comma-separated)",
    )
    parser.add_argument(
        "--cc",
        help="CC recipients (comma-separated)",
    )
    parser.add_argument(
        "--bcc",
        help="BCC recipients (comma-separated)",
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("wip_output"),
        help="Output directory for PDFs and CSV (default: wip_output)",
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Generate PDFs but don't send emails",
    )

    parser.add_argument(
        "--no-consolidate",
        action="store_true",
        help="Send separate email per branch (default: consolidate by recipient)",
    )

    parser.add_argument(
        "--no-stats",
        action="store_true",
        help="Don't include statistics in email body",
    )

    parser.add_argument(
        "--no-exclude-dated",
        action="store_true",
        help="Include service orders with invoice dates",
    )

    parser.add_argument(
        "--accurate-techs",
        action="store_true",
        help="Fetch items for accurate tech counts (slower)",
    )

    return parser.parse_args()


def main() -> int:
    args = parse_args()

    log("Starting WIP report generation...")

    # Load settings
    settings = get_api_settings()

    # Create output directories
    pdf_dir = args.output_dir / "pdfs"
    bodies_dir = args.output_dir / "email_bodies"
    csv_dir = args.output_dir / "csv"

    pdf_dir.mkdir(parents=True, exist_ok=True)
    bodies_dir.mkdir(parents=True, exist_ok=True)
    csv_dir.mkdir(parents=True, exist_ok=True)

    # Initialize services (direct instantiation, not using FastAPI Depends)
    from excede_sdk.client import ExcedeClient as SdkExcedeClient
    from excede_sdk.config import Settings as ExcedeSettings
    from app.infrastructure.excede_client import ExcedeGateway
    from app.services.meta_service import MetaService
    from app.services.service_orders_service import ServiceOrdersService
    from app.services.wip_service import WIPService

    excede_settings = ExcedeSettings()
    sdk = SdkExcedeClient(settings=excede_settings)
    gateway = ExcedeGateway(sdk)
    meta = MetaService(gateway)
    service_orders = ServiceOrdersService(gateway, meta)
    wip_service = WIPService(gateway, meta, service_orders)

    # Fetch WIP data
    log("Fetching open service orders...")

    if args.accurate_techs:
        rows = wip_service.fetch_with_accurate_tech_counts(limit=500, fetch_all=True)
    else:
        rows = wip_service.fetch_open_orders_summary(limit=500, fetch_all=True)

    if not rows:
        log("No open service orders found")
        return 0

    log(f"Found {len(rows)} open service orders")

    # Convert to DataFrame
    df = wip_service.transform_to_dataframe(rows)

    # Save CSV for reference
    from datetime import datetime
    csv_path = csv_dir / f"summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    df.to_csv(csv_path, index=False)
    log(f"Saved CSV to {csv_path}")

    # Determine branches to process
    if args.branches:
        branches = [b.strip() for b in args.branches.split(",")]
    elif args.all:
        branches = df["BrnId"].astype(str).unique().tolist()
    else:
        branches = df["BrnId"].astype(str).unique().tolist()

    branches = [b for b in branches if b]
    log(f"Processing branches: {', '.join(branches)}")

    # Generate branch statistics
    log("Generating statistics...")
    branch_stats = wip_service.generate_branch_stats(df)

    # Write email body files
    (bodies_dir / "email_body_all.txt").write_text(
        branch_stats.get("all", ""), encoding="utf-8"
    )
    for brn_str in branches:
        if brn_str in branch_stats:
            (bodies_dir / f"email_body_Brn_{brn_str}.txt").write_text(
                branch_stats[brn_str], encoding="utf-8"
            )

    # Generate PDFs
    log("Generating PDFs...")
    pdf_gen = PDFGenerator(
        prepared_by=settings.wip_prepared_by,
        timestamp_fmt="%m/%d/%Y %I:%M %p",
    )

    pdf_paths = pdf_gen.generate_pdfs_for_branches(
        output_dir=pdf_dir,
        df=df,
        branches=branches,
        exclude_dated=not args.no_exclude_dated,
    )

    if not pdf_paths:
        log("No PDFs generated")
        return 0

    log(f"Generated {len(pdf_paths)} PDFs")

    # Load email mapping
    branch_emails = load_branch_emails(args.mapping)

    # Override with --to if specified
    if args.to:
        override_recipients = [r.strip() for r in args.to.split(",")]
        branch_emails = {int(b): override_recipients for b in branches if b.isdigit()}

    if not branch_emails:
        log("WARNING: No email recipients configured")
        log("Create a branch_emails.json file or use --to to specify recipients")
        return 0

    # Parse CC/BCC
    cc = [r.strip() for r in args.cc.split(",")] if args.cc else None
    bcc = [r.strip() for r in args.bcc.split(",")] if args.bcc else None

    # Send emails
    log("Preparing emails...")
    email_service = EmailService(
        smtp_host=settings.smtp_host,
        smtp_port=settings.smtp_port,
        smtp_user=settings.smtp_user,
        smtp_password=settings.smtp_password,
        smtp_tls=settings.smtp_tls,
        sender_name=settings.wip_sender_name,
    )

    results = email_service.send_wip_reports(
        pdf_paths=pdf_paths,
        branch_emails=branch_emails,
        branch_stats=branch_stats if not args.no_stats else None,
        cc=cc,
        bcc=bcc,
        subject_template=settings.wip_subject_template,
        body_template=settings.wip_body_template,
        consolidate=not args.no_consolidate,
        include_stats=not args.no_stats,
        dry_run=args.dry_run,
    )

    # Log results
    for result in results:
        branches_str = ", ".join(str(b) for b in result["branches"])
        recipients_str = ", ".join(result["recipients"])
        attachments_str = ", ".join(result["attachments"])

        if result["status"] == "sent":
            log(
                f"✓ Sent {len(result['attachments'])} PDF(s) [{attachments_str}] "
                f"for branch(es) [{branches_str}] → {recipients_str}"
            )
        elif result["status"] == "dry_run":
            log(
                f"[DRY-RUN] Would send {len(result['attachments'])} PDF(s) [{attachments_str}] "
                f"for branch(es) [{branches_str}] → {recipients_str}"
            )
        elif result["status"] == "failed":
            log(
                f"✗ Failed to send for branch(es) [{branches_str}]: {result.get('error', 'Unknown error')}"
            )

    log("Done!")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        log("Interrupted by user")
        sys.exit(130)
    except Exception as e:
        log(f"FATAL ERROR: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)

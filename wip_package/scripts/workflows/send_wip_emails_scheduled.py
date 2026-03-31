#!/usr/bin/env python3
"""
WIP Email Sender - Scheduled Multi-Group Version

Supports sending to different recipient groups at different times.
Uses a mapping file with time-based groups.

Example branch_emails_scheduled.json:
{
  "groups": {
    "morning": {
      "time": "08:00",
      "description": "Branch Managers",
      "branches": {
        "140": ["manager140@example.com"],
        "170": ["manager170@example.com"]
      }
    },
    "midday": {
      "time": "12:00",
      "description": "Supervisors",
      "branches": {
        "140": ["supervisor140@example.com"],
        "170": ["supervisor170@example.com"]
      }
    },
    "afternoon": {
      "time": "15:00",
      "description": "Corporate Office",
      "branches": {
        "140": ["corpoffice@example.com"],
        "170": ["corpoffice@example.com"]
      }
    }
  }
}

Usage:
    # Send to specific group
    python scripts/send_wip_emails_scheduled.py --group morning

    # Send to all groups
    python scripts/send_wip_emails_scheduled.py --all-groups
"""

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

# Add project root to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from app.core.config import get_api_settings
from app.services.email_service import EmailService
from app.services.pdf_generator import PDFGenerator


def log(msg: str) -> None:
    """Print timestamped log message"""
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def load_scheduled_mapping(mapping_file: Path) -> dict:
    """Load time-based group mapping"""
    if not mapping_file.exists():
        raise FileNotFoundError(f"Mapping file not found: {mapping_file}")

    with open(mapping_file) as f:
        data = json.load(f)

    if "groups" not in data:
        raise ValueError("Mapping file must contain 'groups' key")

    return data["groups"]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Send WIP reports to scheduled groups"
    )

    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument(
        "--group",
        help="Send to specific group (e.g., morning, midday, afternoon)",
    )
    target.add_argument(
        "--all-groups",
        action="store_true",
        help="Send to all groups",
    )

    parser.add_argument(
        "--mapping",
        type=Path,
        default=Path("config/branch_emails_scheduled.json"),
        help="Path to scheduled mapping file",
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("wip_output"),
        help="Output directory",
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Test without sending",
    )

    parser.add_argument(
        "--no-stats",
        action="store_true",
        help="Don't include statistics",
    )

    return parser.parse_args()


def send_to_group(
    group_name: str,
    group_config: dict,
    wip_service,
    settings,
    output_dir: Path,
    dry_run: bool = False,
    include_stats: bool = True,
):
    """Send WIP to a specific group"""

    branch_emails = {}
    for brn_str, emails in group_config["branches"].items():
        branch_emails[int(brn_str)] = emails if isinstance(emails, list) else [emails]

    branches = list(branch_emails.keys())
    log(f"Group '{group_name}': {group_config.get('description', 'No description')}")
    log(f"Processing branches: {', '.join(str(b) for b in branches)}")

    # Fetch data
    rows = wip_service.fetch_open_orders_summary(limit=500, fetch_all=True)
    if not rows:
        log("No open service orders found")
        return

    df = wip_service.transform_to_dataframe(rows)

    # Filter to group's branches
    df = df[df["BrnId"].astype(str).isin([str(b) for b in branches])]

    if len(df) == 0:
        log(f"No data for branches in group '{group_name}'")
        return

    # Generate stats
    branch_stats = wip_service.generate_branch_stats(df)

    # Generate PDFs
    pdf_dir = output_dir / "pdfs" / group_name
    pdf_dir.mkdir(parents=True, exist_ok=True)

    pdf_gen = PDFGenerator(
        prepared_by=settings.wip_prepared_by,
        timestamp_fmt="%m/%d/%Y %I:%M %p",
    )

    pdf_paths = pdf_gen.generate_pdfs_for_branches(
        output_dir=pdf_dir,
        df=df,
        branches=[str(b) for b in branches],
        exclude_dated=True,
    )

    log(f"Generated {len(pdf_paths)} PDFs")

    # Send emails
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
        branch_stats=branch_stats if include_stats else None,
        subject_template=settings.wip_subject_template,
        body_template=settings.wip_body_template,
        consolidate=True,
        include_stats=include_stats,
        dry_run=dry_run,
    )

    # Log results
    for result in results:
        branches_str = ", ".join(str(b) for b in result["branches"])
        recipients_str = ", ".join(result["recipients"])

        if result["status"] == "sent":
            log(f"  [OK] Sent to {recipients_str} (branches: {branches_str})")
        elif result["status"] == "dry_run":
            log(f"  [DRY-RUN] Would send to {recipients_str} (branches: {branches_str})")
        elif result["status"] == "failed":
            log(f"  [FAIL] {result.get('error', 'Unknown error')}")


def main() -> int:
    args = parse_args()

    log("Starting WIP scheduled send...")

    # Load mapping
    try:
        groups = load_scheduled_mapping(args.mapping)
    except Exception as e:
        log(f"ERROR loading mapping: {e}")
        return 1

    # Initialize services (direct instantiation, not using FastAPI Depends)
    settings = get_api_settings()

    # Create SDK and gateway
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

    # Determine which groups to send
    if args.group:
        if args.group not in groups:
            log(f"ERROR: Group '{args.group}' not found in mapping")
            log(f"Available groups: {', '.join(groups.keys())}")
            return 1
        groups_to_send = {args.group: groups[args.group]}
    else:
        groups_to_send = groups

    # Send to each group
    for group_name, group_config in groups_to_send.items():
        log(f"\n{'='*50}")
        log(f"Processing group: {group_name}")
        log(f"{'='*50}")

        try:
            send_to_group(
                group_name=group_name,
                group_config=group_config,
                wip_service=wip_service,
                settings=settings,
                output_dir=args.output_dir,
                dry_run=args.dry_run,
                include_stats=not args.no_stats,
            )
        except Exception as e:
            log(f"ERROR in group '{group_name}': {e}")
            import traceback
            traceback.print_exc()

    log("\nDone!")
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

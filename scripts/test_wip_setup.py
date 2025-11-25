#!/usr/bin/env python3
"""
WIP Setup Test Script

Verifies that the WIP system is properly configured.
"""

import os
import sys
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

# Colors for output
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"


def check(condition: bool, success_msg: str, fail_msg: str) -> bool:
    """Print check result"""
    if condition:
        print(f"  {GREEN}[OK]{RESET} {success_msg}")
        return True
    else:
        print(f"  {RED}[FAIL]{RESET} {fail_msg}")
        return False


def main():
    print(f"\n{BLUE}WIP System Setup Verification{RESET}")
    print("=" * 50)

    all_good = True

    # Check 1: Python packages
    print(f"\n{BLUE}1. Checking Python packages...{RESET}")
    try:
        import pandas

        check(True, "pandas installed", "")
    except ImportError:
        check(False, "", "pandas not installed (pip install pandas)")
        all_good = False

    try:
        from reportlab.lib.pagesizes import LETTER

        check(True, "reportlab installed", "")
    except ImportError:
        check(False, "", "reportlab not installed (pip install reportlab)")
        all_good = False

    try:
        from fastapi import FastAPI

        check(True, "fastapi installed", "")
    except ImportError:
        check(False, "", "fastapi not installed (pip install fastapi)")
        all_good = False

    # Check 2: Environment file
    print(f"\n{BLUE}2. Checking environment configuration...{RESET}")

    env_file = Path(".env")
    if check(
        env_file.exists(),
        ".env file exists",
        ".env file not found (copy .env.example to .env)",
    ):
        # Check for required variables
        env_vars = {}
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    env_vars[key.strip()] = value.strip()

        check(
            "API_SMTP_USER" in env_vars
            and env_vars["API_SMTP_USER"] not in ("", "your_email@example.com"),
            f"API_SMTP_USER configured",
            "API_SMTP_USER not set in .env",
        ) or (all_good := False)

        check(
            "API_SMTP_PASSWORD" in env_vars
            and env_vars["API_SMTP_PASSWORD"] not in ("", "your_password"),
            "API_SMTP_PASSWORD configured",
            "API_SMTP_PASSWORD not set in .env",
        ) or (all_good := False)

        check(
            "EXCEDE_SUBJECT" in env_vars and env_vars["EXCEDE_PASSWORD"] not in ("", "your_excede_username"),
            f"Excede USERNAME configured",
            "Excede USERNAME not set in .env",
        ) or (all_good := False)

    else:
        all_good = False

    # Check 3: Branch email mapping
    print(f"\n{BLUE}3. Checking branch email mapping...{RESET}")

    mapping_file = Path("branch_emails.json")
    if check(
        mapping_file.exists(),
        "branch_emails.json exists",
        "branch_emails.json not found (copy branch_emails.json)",
    ):
        try:
            import json

            with open(mapping_file) as f:
                mapping = json.load(f)

            num_branches = len(mapping)
            check(
                num_branches > 0,
                f"{num_branches} branch(es) configured",
                "No branches in mapping",
            )

            if num_branches > 0:
                print(f"    {BLUE}Configured branches:{RESET}")
                for brn, emails in list(mapping.items())[:5]:
                    emails_str = (
                        ", ".join(emails) if isinstance(emails, list) else emails
                    )
                    print(f"      - Branch {brn}: {emails_str}")
                if num_branches > 5:
                    print(f"      ... and {num_branches - 5} more")

        except Exception as e:
            check(False, "", f"Error reading branch_emails.json: {e}")
            all_good = False

    # Check 4: WIP services
    print(f"\n{BLUE}4. Checking WIP services...{RESET}")

    try:
        from app.services.wip_service import WIPService

        check(True, "WIPService imported", "")
    except Exception as e:
        check(False, "", f"Failed to import WIPService: {e}")
        all_good = False

    try:
        from app.services.pdf_generator import PDFGenerator

        check(True, "PDFGenerator imported", "")
    except Exception as e:
        check(False, "", f"Failed to import PDFGenerator: {e}")
        all_good = False

    try:
        from app.services.email_service import EmailService

        check(True, "EmailService imported", "")
    except Exception as e:
        check(False, "", f"Failed to import EmailService: {e}")
        all_good = False

    # Check 5: Scripts
    print(f"\n{BLUE}5. Checking scripts...{RESET}")

    send_script = Path("scripts/send_wip_emails.py")
    check(
        send_script.exists(),
        "send_wip_emails.py found",
        "send_wip_emails.py missing",
    ) or (all_good := False)

    setup_script = Path("scripts/setup_scheduled_task.ps1")
    check(
        setup_script.exists(),
        "setup_scheduled_task.ps1 found",
        "setup_scheduled_task.ps1 missing",
    ) or (all_good := False)

    # Check 6: Output directory
    print(f"\n{BLUE}6. Checking output directories...{RESET}")

    output_dir = Path("wip_output")
    if not output_dir.exists():
        print(
            f"  {YELLOW}[INFO]{RESET} wip_output directory will be created on first run"
        )
    else:
        check(True, "wip_output directory exists", "")

    # Summary
    print("\n" + "=" * 50)
    if all_good:
        print(f"{GREEN}[OK] All checks passed!{RESET}")
        print(f"\n{BLUE}Ready to use:{RESET}")
        print(f"  {YELLOW}python scripts/send_wip_emails.py --all --dry-run{RESET}")
        print()
        print(f"{BLUE}Next steps:{RESET}")
        print(
            f"  1. Test: python scripts/send_wip_emails.py --all --dry-run"
        )
        print(f"  2. Send: python scripts/send_wip_emails.py --all")
        print(
            f"  3. Automate: .\\scripts\\setup_scheduled_task.ps1 (as Administrator)"
        )
    else:
        print(f"{RED}[FAIL] Some checks failed{RESET}")
        print(
            f"\n{YELLOW}Please fix the issues above and run this test again.{RESET}"
        )
        print(f"\n{BLUE}Quick fixes:{RESET}")
        print(f"  • Install packages: pip install pandas reportlab fastapi")
        print(f"  • Configure .env: copy .env.example .env && notepad .env")
        print(
            f"  • Configure emails: copy branch_emails.json branch_emails.json && notepad branch_emails.json"
        )

    print()
    return 0 if all_good else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\nInterrupted")
        sys.exit(130)

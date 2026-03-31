# app/services/email_service.py
"""
Email Service for WIP Reports

Handles sending WIP PDF reports via SMTP.
Based on the original EmailPDFs.py logic.
"""

from __future__ import annotations

import smtplib
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path
from typing import Any

from app.core.config import get_api_settings


class EmailService:
    """Service for sending WIP report emails"""

    def __init__(
        self,
        smtp_host: str | None = None,
        smtp_port: int | None = None,
        smtp_user: str | None = None,
        smtp_password: str | None = None,
        smtp_tls: bool = True,
        sender_name: str = "WIP Reports",
    ):
        settings = get_api_settings()

        self.smtp_host = smtp_host or getattr(settings, "smtp_host", "smtp.office365.com")
        self.smtp_port = smtp_port or getattr(settings, "smtp_port", 587)
        self.smtp_user = smtp_user or getattr(settings, "smtp_user", "")
        self.smtp_password = smtp_password or getattr(settings, "smtp_password", "")
        self.smtp_tls = smtp_tls
        self.sender_name = sender_name

    def _normalize_recipients(self, recipients: str | list[str] | None) -> list[str]:
        """Normalize recipients to list of email addresses"""
        if not recipients:
            return []

        if isinstance(recipients, list):
            return [r.strip() for r in recipients if r and r.strip()]

        # Handle string with separators
        for sep in (";", ","):
            if sep in recipients:
                return [addr.strip() for addr in recipients.split(sep) if addr.strip()]

        return [recipients.strip()]

    def build_message(
        self,
        branch_label: str,
        pdf_paths: list[Path],
        recipients: list[str],
        cc: list[str] | None = None,
        bcc: list[str] | None = None,
        subject_template: str = "Branch {brn} Work-in-Progress",
        body_template: str = "Attached is the latest WIP PDF for branch {brn}.",
        extra_text: str | None = None,
    ) -> EmailMessage:
        """
        Build email message with PDF attachments

        Args:
            branch_label: Branch ID(s) as string (e.g., "140" or "140, 170")
            pdf_paths: List of PDF files to attach
            recipients: List of recipient email addresses
            cc: Optional CC recipients
            bcc: Optional BCC recipients
            subject_template: Subject line template (supports {brn})
            body_template: Body text template (supports {brn})
            extra_text: Optional additional text to append to body

        Returns:
            EmailMessage ready to send
        """
        msg = EmailMessage()

        # Format subject and body
        msg["Subject"] = subject_template.format(brn=branch_label)
        msg["From"] = f"{self.sender_name} <{self.smtp_user}>"
        msg["To"] = ", ".join(recipients)

        if cc:
            msg["Cc"] = ", ".join(cc)
        if bcc:
            msg["Bcc"] = ", ".join(bcc)

        # Build body text
        body = body_template.format(brn=branch_label)

        # Handle literal escape sequences from env vars
        body = body.replace("\\n", "\n").replace("\\t", "\t")

        if extra_text:
            if not body.endswith("\n"):
                body += "\n"
            body = f"{body}\n---\n{extra_text}\n"

        msg.set_content(body, subtype="plain", charset="utf-8")

        # Attach PDFs
        for pdf_path in pdf_paths:
            if not pdf_path.exists():
                continue

            with open(pdf_path, "rb") as f:
                msg.add_attachment(
                    f.read(),
                    maintype="application",
                    subtype="pdf",
                    filename=pdf_path.name,
                )

        return msg

    def send_message(self, msg: EmailMessage) -> None:
        """Send an email message via SMTP"""
        if not self.smtp_user or not self.smtp_password:
            raise ValueError("SMTP credentials not configured")

        with smtplib.SMTP(self.smtp_host, self.smtp_port) as smtp:
            if self.smtp_tls:
                smtp.starttls()
            smtp.login(self.smtp_user, self.smtp_password)
            smtp.send_message(msg)

    def send_wip_reports(
        self,
        pdf_paths: dict[int, Path],
        branch_emails: dict[int, list[str]],
        branch_stats: dict[str, str] | None = None,
        cc: list[str] | None = None,
        bcc: list[str] | None = None,
        subject_template: str = "Branch {brn} Work-in-Progress",
        body_template: str = "Attached is the latest WIP PDF for branch {brn}.",
        consolidate: bool = True,
        include_stats: bool = True,
        dry_run: bool = False,
    ) -> list[dict[str, Any]]:
        """
        Send WIP reports via email

        Args:
            pdf_paths: Dict mapping branch_id -> pdf_path
            branch_emails: Dict mapping branch_id -> list of recipient emails
            branch_stats: Optional dict of statistics text per branch
            cc: Optional CC recipients for all emails
            bcc: Optional BCC recipients for all emails
            subject_template: Subject line template
            body_template: Body text template
            consolidate: If True, group branches by recipient set
            include_stats: If True, include statistics in email body
            dry_run: If True, don't actually send emails

        Returns:
            List of dicts with send results
        """
        results = []

        if consolidate:
            # Group by recipient set
            groups: dict[tuple, dict] = {}

            for brn, pdf_path in pdf_paths.items():
                if not pdf_path.exists():
                    continue

                recipients = branch_emails.get(brn, [])
                if not recipients:
                    continue

                # Create grouping key (normalized recipient sets)
                key = (
                    tuple(sorted(r.lower() for r in recipients)),
                    tuple(sorted(r.lower() for r in (cc or []))),
                    tuple(sorted(r.lower() for r in (bcc or []))),
                )

                grp = groups.setdefault(
                    key,
                    {
                        "recipients": recipients,
                        "cc": cc,
                        "bcc": bcc,
                        "attachments": [],
                        "brns": [],
                    },
                )
                grp["attachments"].append(pdf_path)
                grp["brns"].append(brn)

            # Send consolidated emails
            for grp in groups.values():
                recipients = grp["recipients"]
                attachments = grp["attachments"]
                brns = grp["brns"]

                branch_label = ", ".join(str(b) for b in sorted(brns))

                # Build extra text with stats
                extra_text = None
                if include_stats and branch_stats:
                    stats_parts = []
                    for brn in brns:
                        brn_key = str(brn)
                        if brn_key in branch_stats:
                            stats_parts.append(f"Branch {brn}\n{branch_stats[brn_key]}")
                    if stats_parts:
                        extra_text = "\n\n".join(stats_parts)

                msg = self.build_message(
                    branch_label=branch_label,
                    pdf_paths=attachments,
                    recipients=recipients,
                    cc=grp["cc"],
                    bcc=grp["bcc"],
                    subject_template=subject_template,
                    body_template=body_template,
                    extra_text=extra_text,
                )

                result = {
                    "branches": brns,
                    "recipients": recipients + (grp["cc"] or []) + (grp["bcc"] or []),
                    "attachments": [p.name for p in attachments],
                    "dry_run": dry_run,
                }

                if not dry_run:
                    try:
                        self.send_message(msg)
                        result["status"] = "sent"
                    except Exception as e:
                        result["status"] = "failed"
                        result["error"] = str(e)
                else:
                    result["status"] = "dry_run"

                results.append(result)

        else:
            # Send individual emails per branch
            for brn, pdf_path in pdf_paths.items():
                if not pdf_path.exists():
                    continue

                recipients = branch_emails.get(brn, [])
                if not recipients:
                    continue

                # Build extra text with stats
                extra_text = None
                if include_stats and branch_stats:
                    brn_key = str(brn)
                    if brn_key in branch_stats:
                        extra_text = f"Branch {brn}\n{branch_stats[brn_key]}"

                msg = self.build_message(
                    branch_label=str(brn),
                    pdf_paths=[pdf_path],
                    recipients=recipients,
                    cc=cc,
                    bcc=bcc,
                    subject_template=subject_template,
                    body_template=body_template,
                    extra_text=extra_text,
                )

                result = {
                    "branches": [brn],
                    "recipients": recipients + (cc or []) + (bcc or []),
                    "attachments": [pdf_path.name],
                    "dry_run": dry_run,
                }

                if not dry_run:
                    try:
                        self.send_message(msg)
                        result["status"] = "sent"
                    except Exception as e:
                        result["status"] = "failed"
                        result["error"] = str(e)
                else:
                    result["status"] = "dry_run"

                results.append(result)

        return results

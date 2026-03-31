# app/services/pdf_generator.py
"""
PDF Generator for WIP Reports

Generates PDF reports from service order data using ReportLab.
Based on the original CreatePDFs.py logic.
"""

from __future__ import annotations

import os
import unicodedata
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Spacer, Table, TableStyle

# Page configuration
PAGE_SIZE = landscape(LETTER)
PAGE_WIDTH, PAGE_HEIGHT = PAGE_SIZE
LEFT_MARGIN = RIGHT_MARGIN = 0.25 * inch
TOP_MARGIN = 0.50 * inch
BOTTOM_MARGIN = 0.45 * inch
STYLES = getSampleStyleSheet()

# Column configuration
COLUMNS = [
    "WORK ORDER",
    "DATE CREATED",
    "DAYS SINCE LAST UPDATE",
    "FLEET UNIT ID",
    "VIN",
    "CUSTOMER",
    "SUBTOTAL",
    "ACTUAL HOURS",
    "FLAT HOURS",
]

COLUMN_RENAME = {
    "HrsFlat": "FLAT HOURS",
    "Id": "WORK ORDER",
    "DateCreate": "DATE CREATED",
    "DaysSinceUpdate": "DAYS SINCE LAST UPDATE",
    "FleetUntId": "FLEET UNIT ID",
    "Vin": "VIN",
    "CusName": "CUSTOMER",
    "AmtSubtotal": "SUBTOTAL",
    "HrsActual": "ACTUAL HOURS",
    "UniqueEmpIdLbr": "# OF TECHS",
}


class PDFGenerator:
    """Generates WIP PDF reports"""

    def __init__(
        self,
        prepared_by: str = "Josh Vanderlaan",
        timestamp_fmt: str = "%m/%d/%Y %I:%M %p",
        font_path: str | None = None,
    ):
        self.prepared_by = prepared_by
        self.timestamp_fmt = timestamp_fmt
        self.font_name, self.unicode_ready = self._init_font(font_path)

    def _init_font(self, font_path: str | None = None) -> tuple[str, bool]:
        """Initialize Unicode font if available"""
        candidates = []
        if font_path:
            candidates.append(font_path)

        # Try some common locations
        candidates += [
            r"C:\Windows\Fonts\DejaVuSans.ttf",
            r"C:\Windows\Fonts\arial.ttf",
        ]

        for fp in candidates:
            try:
                if fp and os.path.exists(fp):
                    pdfmetrics.registerFont(TTFont("AppUnicode", fp))
                    return "AppUnicode", True
            except Exception:
                continue

        return "Helvetica", False

    def _ascii_sanitize(self, s: str) -> str:
        """Sanitize string for ASCII-only contexts"""
        if s is None:
            return ""
        s = str(s)
        s = (
            s.replace("\u2013", "-")
            .replace("\u2014", "-")
            .replace("\u2018", "'")
            .replace("\u2019", "'")
            .replace("\u201c", '"')
            .replace("\u201d", '"')
        )
        return (
            unicodedata.normalize("NFKD", s).encode("latin-1", "ignore").decode("latin-1")
        )

    def _fmt_currency(self, v: Any) -> str:
        """Format value as currency"""
        if v in ("", None) or (isinstance(v, float) and pd.isna(v)):
            return "$0.00"
        try:
            if isinstance(v, str):
                v = v.replace("$", "").replace(",", "")
            return f"${float(v):,.2f}"
        except Exception:
            return "$0.00"

    def _build_table(self, df: pd.DataFrame) -> Table:
        """Build ReportLab table from DataFrame"""
        widths = [1.05, 0.8, 0.7, 1.0, 1.9, 2.3, 0.95, 0.85, 0.7]
        widths = [w * inch for w in widths]

        # Header row
        hdr_style = ParagraphStyle(
            name="HeaderWrap",
            parent=STYLES["Normal"],
            alignment=1,
            fontSize=9,
            leading=10,
            fontName=self.font_name,
        )
        from reportlab.platypus import Paragraph

        header = [Paragraph(col, hdr_style) for col in COLUMNS]

        # Character limits per column
        char_lim = [int(w / inch * 14) for w in widths]

        data = [header]

        # Process rows
        for _, r in df.iterrows():
            row = []
            for col, lim in zip(COLUMNS, char_lim):
                val = r.get(col, "")

                # Format based on column type
                if col == "SUBTOTAL":
                    cell = self._fmt_currency(val)
                elif col in ("ACTUAL HOURS", "FLAT HOURS"):
                    try:
                        cell = f"{float(val):.1f}" if val not in ("", None) else "0.0"
                    except Exception:
                        cell = "0.0"
                elif col == "DAYS SINCE LAST UPDATE":
                    try:
                        cell = str(int(float(val))) if val not in ("", None) else "0"
                    except Exception:
                        cell = "0"
                else:
                    cell = str(val) if val not in ("", None) else ""

                # ASCII sanitize if needed
                if isinstance(cell, str) and not self.unicode_ready:
                    cell = self._ascii_sanitize(cell)

                # Truncate if too long
                if len(cell) > lim:
                    cell = cell[: lim - 1] + "."

                row.append(cell)

            data.append(row)

        # Create table
        t = Table(data, colWidths=widths, repeatRows=1)
        ts = TableStyle(
            [
                ("FONTNAME", (0, 0), (-1, -1), self.font_name),
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("VALIGN", (0, 0), (-1, 0), "MIDDLE"),
                ("ALIGN", (0, 1), (-1, -1), "CENTER"),
                ("ALIGN", (5, 1), (5, -1), "LEFT"),  # Customer name left-aligned
                ("ALIGN", (6, 1), (6, -1), "RIGHT"),  # Subtotal right-aligned
                ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
                ("FONTSIZE", (0, 1), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 4),
            ]
        )

        # Alternating row colors
        for i in range(1, len(data)):
            if i % 2:
                ts.add("BACKGROUND", (0, i), (-1, i), colors.whitesmoke)

        t.setStyle(ts)
        return t

    def _create_header_footer(self, brn: int):
        """Create header/footer decorator functions"""

        def header(cv: canvas.Canvas, doc):
            cv.saveState()
            name = (
                self.font_name if self.font_name != "Helvetica" else "Helvetica-Bold"
            )
            cv.setFont(name, 12)
            cv.drawCentredString(
                PAGE_WIDTH / 2, PAGE_HEIGHT - 0.45 * inch, f"Branch Id: {brn}"
            )
            cv.restoreState()

        def footer(cv: canvas.Canvas, doc):
            cv.saveState()
            txt = (
                f"Prepared by {self.prepared_by} "
                f"{datetime.now().strftime(self.timestamp_fmt)}      "
                f"Page {doc.page}"
            )
            cv.setFont(self.font_name, 7)
            cv.drawRightString(
                PAGE_WIDTH - RIGHT_MARGIN, BOTTOM_MARGIN - 0.15 * inch, txt
            )
            cv.restoreState()

        return header, footer

    def generate_pdf(
        self,
        output_path: Path,
        branch_id: int,
        df: pd.DataFrame,
    ) -> Path:
        """
        Generate PDF for a single branch

        Args:
            output_path: Path where PDF will be saved
            branch_id: Branch ID for the header
            df: DataFrame with service order data

        Returns:
            Path to generated PDF
        """
        # Ensure parent directory exists
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Rename columns if needed
        df = df.rename(columns=COLUMN_RENAME).fillna("")

        # Convert numeric columns
        for col in ["SUBTOTAL", "ACTUAL HOURS", "FLAT HOURS"]:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)

        if "DAYS SINCE LAST UPDATE" in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)

        # Sort by date if available
        if "DATE CREATED" in df.columns:
            try:
                df = df.sort_values("DATE CREATED")
            except Exception:
                pass

        # Create PDF document
        doc = SimpleDocTemplate(
            str(output_path),
            pagesize=PAGE_SIZE,
            leftMargin=LEFT_MARGIN,
            rightMargin=RIGHT_MARGIN,
            topMargin=TOP_MARGIN,
            bottomMargin=BOTTOM_MARGIN,
        )

        # Store branch ID on doc for header/footer
        doc._brn = branch_id  # type: ignore

        header, footer = self._create_header_footer(branch_id)

        # Build and save
        doc.build(
            [Spacer(1, 0.1 * inch), self._build_table(df)],
            onFirstPage=lambda c, d: (header(c, d), footer(c, d)),
            onLaterPages=lambda c, d: (header(c, d), footer(c, d)),
        )

        return output_path

    def generate_pdfs_for_branches(
        self,
        output_dir: Path,
        df: pd.DataFrame,
        branches: list[str] | None = None,
        exclude_dated: bool = True,
    ) -> dict[int, Path]:
        """
        Generate PDFs for multiple branches

        Args:
            output_dir: Directory where PDFs will be saved
            df: DataFrame with all service orders
            branches: List of branch IDs to generate (None = all)
            exclude_dated: Exclude orders with invoice dates

        Returns:
            Dict mapping branch_id -> pdf_path
        """
        output_dir.mkdir(parents=True, exist_ok=True)

        # Exclude invoiced orders if requested
        if exclude_dated and "DateInvoice" in df.columns:
            df = df[df["DateInvoice"].astype(str).str.strip() == ""]

        # Filter branches if specified
        if branches:
            df = df[df["BrnId"].astype(str).isin(branches)]

        pdf_paths: dict[int, Path] = {}

        # Generate PDFs per branch
        for brn_str, group in df.groupby("BrnId"):
            if not brn_str:
                continue

            try:
                brn = int(brn_str)
                pdf_path = output_dir / f"Brn_{brn}.pdf"

                self.generate_pdf(pdf_path, brn, group)
                pdf_paths[brn] = pdf_path

            except Exception as e:
                # Log error but continue with other branches
                print(f"Error generating PDF for branch {brn_str}: {e}")

        return pdf_paths

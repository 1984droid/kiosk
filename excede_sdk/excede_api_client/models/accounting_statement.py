# excede_client/models/accounting_statement.py
from __future__ import annotations
from typing import Optional, List
from pydantic import BaseModel, Field

# === Request (used by multiple schedule endpoints) ===
class AccountGeneralLedgerScheduleOpenRequest(BaseModel):
    McaId: Optional[str] = None
    Ctrl: Optional[str] = None
    DateCutOff: str  # ISO 8601 date/time string
    Posted: int = 1
    Schedule: Optional[str] = None


# === Schedule/Open ledger rows (PR_ACSUB_SEL) ===
class PrAcSubSel(BaseModel):
    McaId: Optional[str] = None
    Ctrl: Optional[str] = None
    Xref: Optional[str] = None
    JeId: Optional[int] = None
    Origin: Optional[str] = None
    DatePost: Optional[str] = None
    AmtDb: float = 0.0
    AmtCr: float = 0.0
    Des: Optional[str] = None
    CtrlDes: Optional[str] = None
    XrefDes: Optional[str] = None


# === Individual Item (RPT_ACITM) ===
class ReportAcItem(BaseModel):
    McaId: Optional[str] = None
    Ctrl: Optional[str] = None
    Xref: Optional[str] = None
    JeId: Optional[int] = None
    OriginDes: Optional[str] = None
    Des: Optional[str] = None
    AmtDue: float = 0.0
    DateCreate: Optional[str] = None
    DateDue: Optional[str] = None
    RefOther: Optional[str] = None
    CtrlDes: Optional[str] = None


# === Balance Forward (RPT_ACFWD / aka RPT_ACTRI) ===
class ReportAcForward(BaseModel):
    McaId: Optional[str] = None
    Class: Optional[str] = None
    Des: Optional[str] = None
    AmtBeg: Optional[float] = None
    AmtDb: Optional[float] = None
    AmtCr: Optional[float] = None
    AmtEnd: Optional[float] = None
    AmtChg: Optional[float] = None
    DateEnd: str


# === Cash Collections (RPT_ACCSH) ===
class ReportAcCash(BaseModel):
    McaId: Optional[str] = None
    Ctrl: Optional[str] = None
    Xref: Optional[str] = None
    JeId: Optional[int] = None
    RefOther: Optional[str] = None
    AmtOrig: Optional[float] = None
    AmtDue: Optional[float] = None
    AmtDiff: Optional[float] = None
    DatePost: Optional[str] = None
    Des: Optional[str] = None


# === Journal Entry Item (ACJEITM) ===
class AcJeItem(BaseModel):
    Id: Optional[int] = None
    JeId: Optional[int] = None
    McaId: Optional[str] = None
    Ctrl: Optional[str] = None
    Xref: Optional[str] = None
    AmtDb: Optional[float] = None
    AmtCr: Optional[float] = None
    DatePost: Optional[str] = None
    Des: Optional[str] = None


# === Receipt Header (ACREC) + optional receipt detail (ACRCRITM) ===
class AccountingReceipt(BaseModel):
    RecId: int = 0
    CusId: Optional[str] = None
    Amt: Optional[float] = None
    DatePost: Optional[str] = None
    JeId: Optional[int] = None


class AccountingReceiptItem(BaseModel):
    Id: Optional[int] = None
    RecId: Optional[int] = None
    JeId: Optional[int] = None
    Amt: Optional[float] = None
    Ctrl: Optional[str] = None
    Xref: Optional[str] = None


# === Statement wrapper ===
class CustomerStatement(BaseModel):
    McaId: str
    Ctrl: str
    cutoff: str

    balance_forward: List[ReportAcForward] = Field(default_factory=list)
    open_schedule: List[PrAcSubSel] = Field(default_factory=list)
    individual_items: List[ReportAcItem] = Field(default_factory=list)
    cash_collections: List[ReportAcCash] = Field(default_factory=list)

    @property
    def total_open_due(self) -> float:
        return float(sum((i.AmtDue or 0) for i in self.individual_items))

    @property
    def total_paid_in_period(self) -> float:
        return float(sum((c.AmtOrig or 0) for c in self.cash_collections))

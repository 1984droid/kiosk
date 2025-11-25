# app/schemas/part_managed.py
"""
Part Management DTOs following Excede API patterns.
Handles managed parts, tape parts, promotions, supersessions, and substitutes.
"""
from __future__ import annotations
from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict
from .search_types import SearchRequest, SearchResponse


class PartManagedSearchRequest(SearchRequest):
    """DbSearchCriteria for /api/search/part_managed."""
    pass


class PartTapeSearchRequest(SearchRequest):
    """DbSearchCriteria for /api/search/part_tape."""
    pass


class PartSupersessionSearchRequest(SearchRequest):
    """DbSearchCriteria for /api/search/part_supersession."""
    pass


class PartSubstituteSearchRequest(SearchRequest):
    """DbSearchCriteria for /api/search/part_substitute."""
    pass


class PartManagedRequest(BaseModel):
    """Request body for /api/default/part_managed."""
    model_config = ConfigDict(extra="forbid")

    BrnId: Optional[str] = None
    SrcId: Optional[str] = None
    VenPrtId: Optional[str] = None


class ManagedPart(BaseModel):
    """PTPRT — Managed Part (accept extras to stay future-proof)."""
    model_config = ConfigDict(extra="allow")

    PrtId: Optional[str] = None
    Des: Optional[str] = None
    BrnId: Optional[str] = None
    SrcId: Optional[str] = None
    VenPrtId: Optional[str] = None
    ClaId: Optional[str] = None
    QtyOnHand: Optional[float] = Field(default=0, ge=0)
    QtyOnOrder: Optional[float] = Field(default=0, ge=0)
    QtyMin: Optional[float] = Field(default=0, ge=0)
    QtyMax: Optional[float] = Field(default=0, ge=0)
    AmtCost: Optional[float] = Field(default=0, ge=0)
    AmtPrice: Optional[float] = Field(default=0, ge=0)
    AmtCore: Optional[float] = Field(default=0, ge=0)
    Taxable: Optional[int] = Field(default=0, ge=0)
    Inactive: Optional[int] = Field(default=0, ge=0)
    DateCreate: Optional[str] = None
    DateUpdate: Optional[str] = None
    TS: Optional[str] = Field(default=None, description="rowversion/byte[] base64")


class PTPRTItemListResponse(BaseModel):
    """Response wrapper for part operations (e.g., promote from tape)."""
    model_config = ConfigDict(extra="allow")

    ResponseMessage: Optional[str] = None
    ResponseException: Optional[str] = None
    ResponseCode: Optional[int] = Field(default=None, ge=0)
    Item: Optional[ManagedPart] = None


class PartManagedSearchResponse(SearchResponse[ManagedPart]):
    """Search response for managed parts."""
    pass


class PartAccounting(BaseModel):
    """PTPRTAC — auto accounting per managed part."""
    model_config = ConfigDict(extra="allow")

    Id: int
    BrnId: Optional[str] = None
    SrcId: Optional[str] = None
    AcItm: Optional[str] = None
    McaIdInventory: Optional[str] = None
    McaIdVarianceQty: Optional[str] = None
    McaIdNonInventory: Optional[str] = None
    McaIdCoreCharge: Optional[str] = None
    McaIdCore: Optional[str] = None
    McaIdFreight: Optional[str] = None
    TS: Optional[str] = Field(default=None, description="rowversion/byte[] base64")


class PartAccountingSearchRequest(SearchRequest):
    """/api/search/managed_part_auto_accounting."""
    pass


class PartAccountingSearchResult(SearchResponse[PartAccounting]):
    """Search response for part accounting."""
    pass


class PartTape(BaseModel):
    """PTTAP — vendor tape part."""
    model_config = ConfigDict(extra="allow")

    VenPrtId: Optional[str] = None
    SrcId: Optional[str] = None
    Des: Optional[str] = None
    AmtCost: Optional[float] = Field(default=0, ge=0)
    AmtPrice: Optional[float] = Field(default=0, ge=0)
    QtyOnHand: Optional[float] = Field(default=0, ge=0)
    DateUpdate: Optional[str] = None


class PartTapeSearchResult(SearchResponse[PartTape]):
    """Search response for tape parts."""
    pass


class PartSupersession(BaseModel):
    """PTSUP — "from" part superseded by a "to" part."""
    model_config = ConfigDict(extra="allow")

    PtItmFrom: Optional[str] = None
    PtItmTo: Optional[str] = None


class PartSupersessionSearchResult(SearchResponse[PartSupersession]):
    """Search response for part supersessions."""
    pass


class PartSubstitute(BaseModel):
    """PTSUB — substitute/cross part."""
    model_config = ConfigDict(extra="allow")

    PtItm: Optional[str] = None
    PtItmSub: Optional[str] = None


class PartSubstituteSearchResult(SearchResponse[PartSubstitute]):
    """Search response for part substitutes."""
    pass


# Request/Response DTOs for API endpoints
class PromotePartsRequest(BaseModel):
    """Request to promote parts from tape to managed."""
    model_config = ConfigDict(extra="forbid")

    part_ids: List[str] = Field(..., description="List of part IDs to promote from tape")


class PromotePartsResponse(BaseModel):
    """Response from promote operation."""
    model_config = ConfigDict(extra="allow")

    results: List[PTPRTItemListResponse] = Field(default_factory=list)
    success_count: int = 0
    error_count: int = 0

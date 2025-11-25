# app/schemas/customer.py
"""
Customer-related DTOs following Excede API patterns.
"""
from __future__ import annotations
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict
from .search_types import SearchRequest, SearchResponse


class Customer(BaseModel):
    """Customer entity (ARCUS)."""
    model_config = ConfigDict(extra="allow")

    # Identity
    Id: Optional[str] = Field(None, alias="CusId")
    Name: Optional[str] = Field(None, alias="CusName")
    BillCusId: Optional[str] = None
    BillName: Optional[str] = None

    # Contact
    Phone: Optional[str] = None
    Email: Optional[str] = None
    Contact: Optional[str] = None

    # Address
    Addr1: Optional[str] = None
    Addr2: Optional[str] = None
    City: Optional[str] = None
    State: Optional[str] = None
    Post: Optional[str] = None
    County: Optional[str] = None

    # Business info
    TaxId: Optional[str] = None
    TrmId: Optional[str] = None
    SlsId: Optional[str] = None

    # Status
    Inactive: Optional[int] = Field(default=0, ge=0)
    DateCreate: Optional[str] = None
    DateUpdate: Optional[str] = None


class CustomerEmployee(BaseModel):
    """Customer-Employee link (ARCUSEMP)."""
    model_config = ConfigDict(extra="allow")

    CusId: Optional[str] = None
    EmpId: Optional[str] = None
    Primary: Optional[int] = Field(default=0, ge=0)
    DateCreate: Optional[str] = None


class CustomerSearchRequest(SearchRequest):
    """Search request for customers."""
    pass


class CustomerSearchResponse(SearchResponse[Customer]):
    """Search response for customers."""
    pass


class CustomerEmployeeSearchRequest(SearchRequest):
    """Search request for customer-employee links."""
    pass


class CustomerEmployeeSearchResponse(SearchResponse[CustomerEmployee]):
    """Search response for customer-employee links."""
    pass

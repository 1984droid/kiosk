# app/schemas/search_types.py
"""
Base search request/response types following Excede API patterns.
Mirrors the structure from Excede_Client for consistency.
"""
from __future__ import annotations
from typing import Generic, List, TypeVar
from pydantic import BaseModel, Field, ConfigDict, RootModel

T = TypeVar("T")


class SearchRequest(BaseModel):
    """
    Reusable strict search request template shared by all endpoints.
    All fields are optional for callers; validation is strict on key names.
    """
    model_config = ConfigDict(extra="forbid")

    Where: str = ""  # optional filter expression (Dynamic LINQ)
    Includes: List[str] = Field(default_factory=list)
    OrderBy: str = ""  # optional order by clause
    Limit: int = Field(default=100, ge=0, le=500)
    Skip: int = Field(default=0, ge=0)


class SearchResponse(BaseModel, Generic[T]):
    """
    Reusable paginated response template.
    Permissive to tolerate server-side field additions while keeping
    typed Items collections.
    """
    model_config = ConfigDict(extra="allow")

    TotalItems: int = Field(default=0, ge=0)
    Items: List[T] = Field(default_factory=list)
    Limit: int = Field(default=0, ge=0)
    Skip: int = Field(default=0, ge=0)


class ArrayResponse(RootModel[List[T]], Generic[T]):
    """For endpoints that return a bare JSON array (no paging envelope)."""
    # Note: RootModel doesn't support model_config['extra']
    # It automatically validates only the root type

    root: List[T]

    def items(self) -> List[T]:  # convenience helper
        return self.root

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Generic, TypeVar, Optional, List, Dict

from excede_sdk.excede_api_client.types import UNSET, Unset

from app.infrastructure.excede_client import ExcedeGateway
from app.schemas.meta import Branch, Employee, StatusCode


T = TypeVar("T")


@dataclass
class _CacheEntry(Generic[T]):
    value: List[T]
    expires_at: datetime


class MetaService:
    """
    Reference / lookup data (branches, employees, statuses) with simple
    in-memory TTL caching.
    """

    def __init__(self, gateway: ExcedeGateway, ttl_minutes: int = 30) -> None:
        self._gateway = gateway
        self._ttl = timedelta(minutes=ttl_minutes)

        # Make sure all caches are defined here
        self._branches_cache: Optional[_CacheEntry[Branch]] = None
        self._employees_cache: Optional[_CacheEntry[Employee]] = None
        # Note: Status lookups now use COLOOKUP directly via ExcedeGateway cache

    # ------------------------------------------------------------------ #
    # Helpers
    # ------------------------------------------------------------------ #

    def _is_valid(self, entry: Optional[_CacheEntry]) -> bool:
        return entry is not None and entry.expires_at > datetime.utcnow()

    @staticmethod
    def _norm(value):
        if value is None or isinstance(value, Unset) or value is UNSET:
            return None
        return value

    # ------------------------------------------------------------------ #
    # Branches
    # ------------------------------------------------------------------ #

    def get_branches(self) -> List[Branch]:
        if self._is_valid(self._branches_cache):
            return self._branches_cache.value

        # Uses ExcedeGateway.search_branches (you already implemented this)
        rows = self._gateway.search_branches(where="", limit=500)

        branches: List[Branch] = []
        for r in rows:
            # COBRN typically has id/name/addr1/addr2/city/state/post
            brn_id = self._norm(getattr(r, "brn_id", None)) or self._norm(
                getattr(r, "id", None)
            )
            if brn_id is None:
                continue

            name = self._norm(getattr(r, "name", None)) or str(brn_id)

            branches.append(
                Branch(
                    id=str(brn_id),
                    name=name,
                    address1=self._norm(getattr(r, "addr1", None)),
                    address2=self._norm(getattr(r, "addr2", None)),
                    city=self._norm(getattr(r, "city", None)),
                    state=self._norm(getattr(r, "state", None)),
                    postal_code=self._norm(getattr(r, "post", None)),
                )
            )

        self._branches_cache = _CacheEntry(
            value=branches,
            expires_at=datetime.utcnow() + self._ttl,
        )
        return branches

    # ------------------------------------------------------------------ #
    # Employees
    # ------------------------------------------------------------------ #

    def get_employees(self) -> List[Employee]:
        if self._is_valid(self._employees_cache):
            return self._employees_cache.value

        # If you only want active: where="Inactive eq 0"
        rows = self._gateway.search_employees(where="", limit=1000)

        employees: List[Employee] = []
        for r in rows:
            emp_id = self._norm(getattr(r, "id", None))
            if emp_id is None:
                continue

            # Display name: Name, or First + Last, or fall back to id
            name = (
                self._norm(getattr(r, "name", None))
                or " ".join(
                    part
                    for part in (
                        self._norm(getattr(r, "name_first", None)),
                        self._norm(getattr(r, "name_last", None)),
                    )
                    if part
                )
                or str(emp_id)
            )

            inactive_raw = getattr(r, "inactive", UNSET)
            inactive: Optional[bool] = None
            if not isinstance(inactive_raw, Unset) and inactive_raw is not UNSET and inactive_raw is not None:
                try:
                    inactive = bool(int(inactive_raw))
                except (TypeError, ValueError):
                    inactive = None

            dept = self._norm(getattr(r, "dept", None))
            branch_id = self._norm(getattr(r, "brn_id", None))

            employees.append(
                Employee(
                    id=str(emp_id),
                    name=name,
                    inactive=inactive,
                    dept=dept,
                    branch_id=str(branch_id) if branch_id is not None else None,
                )
            )

        self._employees_cache = _CacheEntry(
            value=employees,
            expires_at=datetime.utcnow() + self._ttl,
        )
        return employees

    def refresh_employees(self) -> List[Employee]:
        """Force a reload of employees now."""
        self._employees_cache = None
        return self.get_employees()

    def employee_name_for(self, emp_id: str | None) -> str | None:
        if not emp_id:
            return None
        emps = self.get_employees()
        by_id: Dict[str, str] = {e.id: e.name or e.id for e in emps}
        return by_id.get(emp_id)

    # ------------------------------------------------------------------ #
    # Universal COLOOKUP label resolver (all codes use same flat table)
    # ------------------------------------------------------------------ #

    def get_label(self, code: int | None) -> str | None:
        """
        Get label from COLOOKUP for any code (universal lookup).

        COLOOKUP is a flat table where every code has one meaning across Excede.
        Examples:
            - 753 -> "Open" (service order status)
            - 311 -> "Used" (vehicle condition)
            - 335 -> "In Stock" (vehicle status)

        Args:
            code: Any code to look up in COLOOKUP.Id

        Returns:
            Label from COLOOKUP.Des1 or None if not found
        """
        if code is None:
            return None

        return self._gateway.get_colookup_label(code)

    # Legacy aliases for backward compatibility
    def status_label_for(self, code: int) -> str:
        """Get service order status label (alias for get_label with fallback)"""
        label = self.get_label(code)
        return label if label else f"Status {code}"

    def get_vehicle_condition_label(self, condition_code: int | None) -> str | None:
        """Get vehicle condition label (alias for get_label)"""
        return self.get_label(condition_code)

    def get_vehicle_status_label(self, status_code: int | None) -> str | None:
        """Get vehicle status label (alias for get_label)"""
        return self.get_label(status_code)

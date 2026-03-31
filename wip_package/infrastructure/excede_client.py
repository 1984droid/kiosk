from __future__ import annotations

import logging
from typing import Any, List

from excede_sdk.client import ExcedeClient
from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria

from excede_sdk.excede_api_client.models.svsls import SVSLS
from excede_sdk.excede_api_client.models.svsls_db_search_result import SVSLSDbSearchResult
from excede_sdk.excede_api_client.models.svslsops import SVSLSOPS
from excede_sdk.excede_api_client.models.svslsops_db_search_result import SVSLSOPSDbSearchResult
from excede_sdk.excede_api_client.models.svslsitm import SVSLSITM
from excede_sdk.excede_api_client.models.svslsitm_db_search_result import SVSLSITMDbSearchResult
from excede_sdk.excede_api_client.types import UNSET, Unset

from excede_sdk.excede_api_client.models.cobrn import COBRN
from excede_sdk.excede_api_client.models.cobrn_db_search_result import COBRNDbSearchResult

from excede_sdk.excede_api_client.models.coemp import COEMP
from excede_sdk.excede_api_client.models.coemp_db_search_result import COEMPDbSearchResult
from excede_sdk.excede_api_client.models.coemplbr import COEMPLBR
from excede_sdk.excede_api_client.models.coemplbr_db_search_result import COEMPLBRDbSearchResult

from excede_sdk.excede_api_client.models.colookup import COLOOKUP
from excede_sdk.excede_api_client.models.colookup_db_search_result import COLOOKUPDbSearchResult

from excede_sdk.excede_api_client.models.vhvin import VHVIN
from excede_sdk.excede_api_client.models.vhvin_db_search_result import VHVINDbSearchResult

from excede_sdk.excede_api_client.models.cocus import COCUS
from excede_sdk.excede_api_client.models.cocus_db_search_result import COCUSDbSearchResult

logger = logging.getLogger(__name__)


class ExcedeGateway:

    def __init__(self, client: ExcedeClient) -> None:
        self._client = client
        self._employee_name_cache: dict[str, str] = {}
        self._lookup_cache: dict[str, dict[int, str]] = {}  # {name: {id: des1}}

    # --- helper to normalize UNSET/None to str or None ---
    @staticmethod
    def _coerce_str(value) -> str | None:
        if value is None or isinstance(value, Unset) or value is UNSET:
            return None
        return str(value)

    # You can later expand this with caching or more sophisticated lifecycle control
    def build_excede_client() -> ExcedeClient:
        settings = Settings()  # picks up EXCEDE_* from .env / environment
        return ExcedeClient(settings)

    def get_employee(self, emp_id: str) -> COEMP | None:
        """
        Fetch a single employee record by Id (COEMP).
        """
        if not emp_id:
            return None

        result = self._client.dispatch(
            "excede_sdk.excede_api_client.api.employee.get_api_employee_emp_id",
            emp_id=emp_id,
        )

        # Parsed object (what we want)
        if isinstance(result, COEMP):
            return result

        # Some variants of dispatch may give you a dict
        if isinstance(result, dict):
            try:
                return COEMP.from_dict(result)
            except Exception as exc:  # optional extra safety
                logger.warning("Failed to parse COEMP dict for %s: %r", emp_id, exc)
                return None

        logger.warning(
            "Unexpected result type from employee get for %s: %r",
            emp_id,
            type(result),
        )
        logger.debug("Employee get result payload: %r", result)
        return None

    def get_employee_name(self, emp_id: str | None) -> str | None:
        """
        Return a display name for an employee, with a small in-memory cache.
        """
        if not emp_id:
            return None

        # cache hit
        if emp_id in self._employee_name_cache:
            return self._employee_name_cache[emp_id]

        emp = self.get_employee(emp_id)
        if not emp:
            return None

        name = (
            self._coerce_str(emp.name)
            or " ".join(
                part
                for part in (
                    self._coerce_str(emp.name_first),
                    self._coerce_str(emp.name_last),
                )
                if part
            )
        )

        if not name:
            name = emp_id  # last-resort fallback

        self._employee_name_cache[emp_id] = name
        return name

    def search_employees(
        self,
        where: str = "",
        order_by: str | None = None,
        limit: int | None = 500,
        skip: int | None = None,
        includes: list[str] | None = None,
    ) -> list[COEMP]:
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }
        if includes:
            criteria_kwargs["includes"] = includes

        criteria = DbSearchCriteria(**criteria_kwargs)

        result = self._client.dispatch(
            "excede_sdk.excede_api_client.api.employee.post_api_search_employee",
            body=criteria,
        )

        if isinstance(result, COEMPDbSearchResult):
            items = result.items
            if isinstance(items, Unset) or items is None:
                return []
            return list(items)

        if isinstance(result, dict):
            raw_items = result.get("Items") or result.get("items") or []
            rows: list[COEMP] = []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, COEMP):
                        rows.append(obj)
                    elif isinstance(obj, dict):
                        rows.append(COEMP.from_dict(obj))
            return rows

        logger.warning("Unexpected result type from employee search: %r", type(result))
        logger.debug("Employee search payload: %r", result)
        return []

    def search_employee_punches(
        self,
        where: str = "",
        order_by: str | None = None,
        limit: int | None = 500,
        skip: int | None = None,
    ) -> list[COEMPLBR]:
        """
        POST /api/search/employee_punch (DB search for COEMPLBR)

        JSON shape (based on COEMPLBRDbSearchResult):
        {
          "TotalItems": ...,
          "Items": [ { ...COEMPLBR... }, ... ],
          "Limit": ...,
          "Skip": ...
        }
        """
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }

        criteria = DbSearchCriteria(**criteria_kwargs)

        # NOTE: verify this dispatch string against your generated client.
        logger.debug(f"Searching employee_punch with WHERE: {where[:500]}")
        try:
            result = self._client.dispatch(
                "excede_sdk.excede_api_client.api.employee_punch.post_api_search_employee_punch",
                body=criteria,
            )
        except Exception as e:
            logger.error(f"Employee punch search EXCEPTION. WHERE: {where[:200]}, Error: {e}")
            return []

        if result is None:
            logger.error(f"Employee punch search returned None. WHERE: {where[:200]}")
            return []

        if isinstance(result, COEMPLBRDbSearchResult):
            items = result.items
            if isinstance(items, Unset) or items is None:
                return []
            return list(items)

        if isinstance(result, dict):
            raw_items = result.get("Items") or result.get("items") or []
            rows: list[COEMPLBR] = []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, COEMPLBR):
                        rows.append(obj)
                    elif isinstance(obj, dict):
                        rows.append(COEMPLBR.from_dict(obj))
            return rows

        logger.warning(
            "Unexpected result type from employee_punch search: %r",
            type(result),
        )
        logger.debug("Result payload: %r", result)
        return []

    def get_punches_for_item_ids(
        self,
        item_ids: list[int],
    ) -> dict[int, list[COEMPLBR]]:
        """
        Return punches grouped by ParentItmId for the given SVSLSITM ids.
        """
        if not item_ids:
            return {}

        id_list = ",".join(str(i) for i in item_ids)
        where = f"ParentItmId in ({id_list})"

        punches = self.search_employee_punches(where=where, limit=5000)
        by_parent: dict[int, list[COEMPLBR]] = {}

        for punch in punches:
            parent_id = punch.parent_itm_id
            if isinstance(parent_id, Unset) or parent_id is None:
                continue
            parent_id = int(parent_id)
            by_parent.setdefault(parent_id, []).append(punch)

        return by_parent

    # ------------------------------------------------------------------ #
    # Headers (SVSLS) – service order header level
    # ------------------------------------------------------------------ #
    def search_service_order_headers(
        self,
        where: str,
        includes: list[str] | None = None,
        order_by: str | None = None,
        limit: int | None = 200,
        skip: int | None = None,
        fetch_all: bool = False,
    ) -> List[SVSLS]:
        """
        POST /api/search/service_order_header

        Args:
            where: OData-style WHERE clause
            includes: Optional list of navigation properties to include
            order_by: Optional ORDER BY clause
            limit: Maximum number of results per page (default 200)
            skip: Number of results to skip
            fetch_all: If True, automatically paginate to fetch all results
        """
        if not fetch_all:
            # Single request mode (legacy behavior)
            criteria_kwargs: dict[str, Any] = {
                "where": where,
                "order_by": order_by if order_by is not None else UNSET,
                "limit": limit if limit is not None else UNSET,
                "skip": skip if skip is not None else UNSET,
            }
            if includes:
                criteria_kwargs["includes"] = includes

            criteria = DbSearchCriteria(**criteria_kwargs)

            logger.debug(f"Searching service_order_header with WHERE: {where[:500]}")
            try:
                result = self._client.dispatch(
                    "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
                    body=criteria,
                )
            except Exception as e:
                logger.error(f"Service order header search EXCEPTION. WHERE: {where[:200]}, Error: {e}")
                return []

            if result is None:
                logger.error(f"Service order header search returned None. WHERE: {where[:200]}")
                return []

            if isinstance(result, SVSLSDbSearchResult):
                items = result.items
                if isinstance(items, Unset) or items is None:
                    return []
                return list(items)

            if isinstance(result, dict):
                raw_items = result.get("Items") or result.get("items") or []
                rows: List[SVSLS] = []
                if isinstance(raw_items, list):
                    for obj in raw_items:
                        if isinstance(obj, SVSLS):
                            rows.append(obj)
                        elif isinstance(obj, dict):
                            rows.append(SVSLS.from_dict(obj))
                return rows

            logger.warning(
                "Unexpected result type from service_order_header search: %r",
                type(result),
            )
            logger.debug("Result payload: %r", result)
            return []

        # Pagination mode - fetch all results
        all_rows: List[SVSLS] = []
        page_size = limit if limit and limit > 0 else 200
        current_skip = skip if skip else 0

        while True:
            criteria_kwargs: dict[str, Any] = {
                "where": where,
                "order_by": order_by if order_by is not None else UNSET,
                "limit": page_size,
                "skip": current_skip,
            }
            if includes:
                criteria_kwargs["includes"] = includes

            criteria = DbSearchCriteria(**criteria_kwargs)

            try:
                result = self._client.dispatch(
                    "excede_sdk.excede_api_client.api.service_order.post_api_search_service_order_header",
                    body=criteria,
                )
            except Exception as e:
                logger.error(f"Service order header pagination failed. WHERE: {where[:200]}, Skip: {current_skip}, Error: {e}")
                break

            page_rows: List[SVSLS] = []

            if isinstance(result, SVSLSDbSearchResult):
                items = result.items
                if isinstance(items, Unset) or items is None:
                    break
                page_rows = list(items)
            elif isinstance(result, dict):
                raw_items = result.get("Items") or result.get("items") or []
                if isinstance(raw_items, list):
                    for obj in raw_items:
                        if isinstance(obj, SVSLS):
                            page_rows.append(obj)
                        elif isinstance(obj, dict):
                            page_rows.append(SVSLS.from_dict(obj))
            else:
                logger.warning(
                    "Unexpected result type from service_order_header search: %r",
                    type(result),
                )
                logger.debug("Result payload: %r", result)
                break

            # If no results, we've reached the end
            if not page_rows:
                break

            all_rows.extend(page_rows)
            current_skip += page_size

        logger.info(f"Fetched {len(all_rows)} total service order headers across {(current_skip // page_size) + 1} pages")
        return all_rows

    # ------------------------------------------------------------------ #
    # Operations (SVSLSOPS) – job/operation level
    # ------------------------------------------------------------------ #
    def search_service_order_operations(
        self,
        where: str,
        includes: list[str] | None = None,
        order_by: str | None = None,
        limit: int | None = 200,
        skip: int | None = None,
    ) -> List[SVSLSOPS]:
        """
        POST /api/search/service_order_operation
        """
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }
        if includes:
            criteria_kwargs["includes"] = includes

        criteria = DbSearchCriteria(**criteria_kwargs)

        result = self._client.dispatch(
            "excede_sdk.excede_api_client.api.service_order_operation.post_api_search_service_order_operation",
            body=criteria,
        )

        if isinstance(result, SVSLSOPSDbSearchResult):
            items = result.items
            if isinstance(items, Unset) or items is None:
                return []
            return list(items)

        if isinstance(result, dict):
            raw_items = result.get("Items") or result.get("items") or []
            rows: List[SVSLSOPS] = []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, SVSLSOPS):
                        rows.append(obj)
                    elif isinstance(obj, dict):
                        rows.append(SVSLSOPS.from_dict(obj))
            return rows

        logger.warning(
            "Unexpected result type from service_order_operation search: %r",
            type(result),
        )
        logger.debug("Result payload: %r", result)
        return []

    # ------------------------------------------------------------------ #
    # Items (SVSLSITM) – line item level
    # ------------------------------------------------------------------ #
    def search_service_order_items(
        self,
        where: str,
        includes: list[str] | None = None,
        order_by: str | None = None,
        limit: int | None = 200,
        skip: int | None = None,
    ) -> List[SVSLSITM]:
        """
        POST /api/search/service_order_operation_item
        """
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }
        if includes:
            criteria_kwargs["includes"] = includes

        criteria = DbSearchCriteria(**criteria_kwargs)

        result = self._client.dispatch(
            "excede_sdk.excede_api_client.api.service_order_operation_item.post_api_search_service_order_operation_item",
            body=criteria,
        )

        if isinstance(result, SVSLSITMDbSearchResult):
            items = result.items
            if isinstance(items, Unset) or items is None:
                return []
            return list(items)

        if isinstance(result, dict):
            raw_items = result.get("Items") or result.get("items") or []
            rows: List[SVSLSITM] = []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, SVSLSITM):
                        rows.append(obj)
                    elif isinstance(obj, dict):
                        rows.append(SVSLSITM.from_dict(obj))
            return rows

        logger.warning(
            "Unexpected result type from service_order_operation_item search: %r",
            type(result),
        )
        logger.debug("Result payload: %r", result)
        return []

    def search_branches(
        self,
        where: str = "",
        order_by: str | None = None,
        limit: int | None = 200,
        includes: list[str] | None = None,
        skip: int | None = None,
    ) -> list[COBRN]:
        """
        Call /api/search/branch and return a plain list[COBRN].

        JSON shape (from OpenAPI):
        {
          "Where": "...",
          "Includes": [...],
          "OrderBy": "...",
          "Limit": N,
          "Skip": N
        }

        Response is COBRNDbSearchResult:
        {
          "TotalItems": ...,
          "Items": [ { ...COBRN... }, ... ],
          "Limit": ...,
          "Skip": ...
        }
        """
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }
        if includes:
            criteria_kwargs["includes"] = includes

        criteria = DbSearchCriteria(**criteria_kwargs)

        result: Any = self._client.dispatch(
            "excede_sdk.excede_api_client.api.branch.post_api_search_branch",
            body=criteria,
        )

        # Typed result
        if isinstance(result, COBRNDbSearchResult):
            items = result.items
            if isinstance(items, Unset) or items is None:
                return []
            return list(items)

        # Raw dict result (fallback from call_parsed)
        if isinstance(result, dict):
            # Excede tends to use "Items" (Pascal-case); be defensive
            raw_items = result.get("Items") or result.get("items") or []
            rows: list[COBRN] = []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, COBRN):
                        rows.append(obj)
                    elif isinstance(obj, dict):
                        rows.append(COBRN.from_dict(obj))
            return rows

        logger.warning(
            "Unexpected result type from branch search: %r", type(result)
        )
        logger.debug("Branch search result: %r", result)
        return []

    # ------------------------------------------------------------------ #
    # Company Lookups (COLOOKUP) - status codes, etc
    # ------------------------------------------------------------------ #

    def search_company_lookup(
        self,
        where: str = "",
        order_by: str | None = None,
        limit: int | None = 1000,
        skip: int | None = None,
    ) -> list[COLOOKUP]:
        """
        Search company lookup table (status codes, payment methods, etc.)

        Example WHERE: Name eq "SO_STATUS"
        Returns list of COLOOKUP with Id, Name, Des1, Des2, etc.
        """
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }

        criteria = DbSearchCriteria(**criteria_kwargs)

        result = self._client.dispatch(
            "excede_sdk.excede_api_client.api.company_lookup.post_api_search_company_lookup",
            body=criteria,
        )

        if isinstance(result, COLOOKUPDbSearchResult):
            items = result.items
            if isinstance(items, Unset) or items is None:
                return []
            return list(items)

        if isinstance(result, dict):
            raw_items = result.get("Items") or result.get("items") or []
            rows: list[COLOOKUP] = []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, COLOOKUP):
                        rows.append(obj)
                    elif isinstance(obj, dict):
                        rows.append(COLOOKUP.from_dict(obj))
            return rows

        logger.warning(
            "Unexpected result type from company_lookup search: %r", type(result)
        )
        return []

    def get_lookup_table(self, lookup_name: str, force_refresh: bool = False) -> dict[int, str]:
        """
        Get a lookup table by name with caching.

        Args:
            lookup_name: The Name field value (e.g., "SO_STATUS", "PYMT_MTHD")
            force_refresh: Force cache refresh

        Returns:
            Dict mapping Id (int) -> Des1 (str)

        Example:
            status_labels = gateway.get_lookup_table("SO_STATUS")
            label = status_labels.get(100, "Unknown")
        """
        if not force_refresh and lookup_name in self._lookup_cache:
            return self._lookup_cache[lookup_name]

        rows = self.search_company_lookup(where=f'Name eq "{lookup_name}"')

        lookup_dict = {}
        for row in rows:
            # Extract ID and Des1
            id_val = getattr(row, 'id', None)
            des1 = getattr(row, 'des_1', None) or getattr(row, 'des1', None)

            if not isinstance(id_val, (Unset, type(None))) and not isinstance(des1, (Unset, type(None))):
                try:
                    lookup_dict[int(id_val)] = str(des1)
                except (ValueError, TypeError):
                    pass

        self._lookup_cache[lookup_name] = lookup_dict
        logger.info(f"Cached lookup table '{lookup_name}' with {len(lookup_dict)} entries")
        return lookup_dict

    def get_status_label(self, status_code: int | None, lookup_name: str = "SO_STATUS") -> str:
        """
        Get human-readable label for a status code.

        Args:
            status_code: Numeric status code
            lookup_name: Lookup table name (default: SO_STATUS for service orders)

        Returns:
            Human-readable label or "Unknown"
        """
        if status_code is None:
            return "Unknown"

        lookup_table = self.get_lookup_table(lookup_name)
        return lookup_table.get(status_code, f"Status {status_code}")

    def get_colookup_label(self, code: int) -> str | None:
        """
        Get label directly from COLOOKUP by Id (without Name filtering).

        This is for codes that exist directly in COLOOKUP without a Name group.
        Example: condition_code=311 -> COLOOKUP.Id=311 -> COLOOKUP.Des1="Used"

        Args:
            code: The code to look up (COLOOKUP.Id)

        Returns:
            Label from COLOOKUP.Des1 or None if not found
        """
        rows = self.search_company_lookup(where=f'Id eq {code}', limit=1)

        if not rows:
            return None

        row = rows[0]
        des1 = getattr(row, 'des_1', None) or getattr(row, 'des1', None)

        if isinstance(des1, (Unset, type(None))):
            return None

        return str(des1)

    # ------------------------------------------------------------------ #
    # Vehicles (VHVIN)
    # ------------------------------------------------------------------ #

    def search_vehicles(
        self,
        where: str,
        includes: list[str] | None = None,
        order_by: str | None = None,
        limit: int | None = 200,
        skip: int | None = None,
    ) -> List[VHVIN]:
        """
        POST /api/search/vehicle

        Search vehicles in the VHVIN table.

        Args:
            where: OData-style WHERE clause (e.g., 'Id eq "U12345"' or 'CusId eq "C001"')
            includes: Optional list of navigation properties to include
            order_by: Optional ORDER BY clause
            limit: Maximum number of results (default 200)
            skip: Number of results to skip

        Returns:
            List of VHVIN records

        Example WHERE clauses:
            - By unit ID: 'Id eq "U12345"'
            - By VIN: 'Vin eq "1HGBH41JXMN109186"'
            - By customer: 'CusId eq "C001"'
            - By fleet: 'FleetUntId eq "FL-001"'
        """
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }
        if includes:
            criteria_kwargs["includes"] = includes

        criteria = DbSearchCriteria(**criteria_kwargs)

        logger.debug(f"Searching vehicles with WHERE: {where[:500]}")
        try:
            result = self._client.dispatch(
                "excede_sdk.excede_api_client.api.vehicle.post_api_search_vehicle",
                body=criteria,
            )
        except Exception as e:
            logger.error(f"Vehicle search EXCEPTION. WHERE: {where[:200]}, Error: {e}")
            return []

        if result is None:
            logger.error(f"Vehicle search returned None. WHERE: {where[:200]}")
            return []

        if isinstance(result, VHVINDbSearchResult):
            items = result.items
            if isinstance(items, Unset) or items is None:
                return []
            return list(items)

        if isinstance(result, dict):
            raw_items = result.get("Items") or result.get("items") or []
            rows: List[VHVIN] = []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, VHVIN):
                        rows.append(obj)
                    elif isinstance(obj, dict):
                        rows.append(VHVIN.from_dict(obj))
            return rows

        logger.warning(
            "Unexpected result type from vehicle search: %r",
            type(result),
        )
        logger.debug("Result payload: %r", result)
        return []

    def get_vehicle_by_id(self, unit_id: str) -> VHVIN | None:
        """
        Get a single vehicle by unit ID.

        Args:
            unit_id: The unit ID (VHVIN.Id)

        Returns:
            VHVIN record or None if not found
        """
        if not unit_id:
            return None

        try:
            result = self._client.dispatch(
                "excede_sdk.excede_api_client.api.vehicle.get_api_vehicle_unt_id",
                unt_id=unit_id,
            )
        except Exception as e:
            logger.error(f"Failed to get vehicle {unit_id}: {e}")
            return None

        if isinstance(result, VHVIN):
            return result

        if isinstance(result, dict):
            try:
                return VHVIN.from_dict(result)
            except Exception as exc:
                logger.warning("Failed to parse VHVIN dict for %s: %r", unit_id, exc)
                return None

        logger.warning(
            "Unexpected result type from vehicle get for %s: %r",
            unit_id,
            type(result),
        )
        return None

    # ------------------------------------------------------------------ #
    # Customers (COCUS)
    # ------------------------------------------------------------------ #

    def search_customers(
        self,
        where: str,
        includes: list[str] | None = None,
        order_by: str | None = None,
        limit: int | None = 200,
        skip: int | None = None,
    ) -> List[COCUS]:
        """
        POST /api/search/customer

        Search customers in the COCUS table.

        Args:
            where: OData-style WHERE clause (e.g., 'Id eq "C001"' or 'Name contains "Acme"')
            includes: Optional list of navigation properties to include
            order_by: Optional ORDER BY clause
            limit: Maximum number of results (default 200)
            skip: Number of results to skip

        Returns:
            List of COCUS records

        Example WHERE clauses:
            - By customer ID: 'Id eq "C001"'
            - By name (contains): 'substringof("Acme", Name)'
            - Active customers: 'Inactive eq 0'
        """
        criteria_kwargs: dict[str, Any] = {
            "where": where,
            "order_by": order_by if order_by is not None else UNSET,
            "limit": limit if limit is not None else UNSET,
            "skip": skip if skip is not None else UNSET,
        }
        if includes:
            criteria_kwargs["includes"] = includes

        criteria = DbSearchCriteria(**criteria_kwargs)

        logger.debug(f"Searching customers with WHERE: {where[:500]}")
        try:
            result = self._client.dispatch(
                "excede_sdk.excede_api_client.api.customer.post_api_search_customer",
                body=criteria,
            )
        except Exception as e:
            logger.error(f"Customer search EXCEPTION. WHERE: {where[:200]}, Error: {e}")
            return []

        if result is None:
            logger.error(f"Customer search returned None. WHERE: {where[:200]}")
            return []

        if isinstance(result, COCUSDbSearchResult):
            items = result.items
            if isinstance(items, Unset) or items is None:
                return []
            return list(items)

        if isinstance(result, dict):
            raw_items = result.get("Items") or result.get("items") or []
            rows: List[COCUS] = []
            if isinstance(raw_items, list):
                for obj in raw_items:
                    if isinstance(obj, COCUS):
                        rows.append(obj)
                    elif isinstance(obj, dict):
                        rows.append(COCUS.from_dict(obj))
            return rows

        logger.warning(
            "Unexpected result type from customer search: %r",
            type(result),
        )
        logger.debug("Result payload: %r", result)
        return []

    def get_customer_by_id(self, cus_id: str) -> COCUS | None:
        """
        Get a single customer by customer ID.

        Args:
            cus_id: The customer ID (COCUS.Id)

        Returns:
            COCUS record or None if not found
        """
        if not cus_id:
            return None

        try:
            result = self._client.dispatch(
                "excede_sdk.excede_api_client.api.customer.get_api_customer_cus_id",
                cus_id=cus_id,
            )
        except Exception as e:
            logger.error(f"Failed to get customer {cus_id}: {e}")
            return None

        if isinstance(result, COCUS):
            return result

        if isinstance(result, dict):
            try:
                return COCUS.from_dict(result)
            except Exception as exc:
                logger.warning("Failed to parse COCUS dict for %s: %r", cus_id, exc)
                return None

        logger.warning(
            "Unexpected result type from customer get for %s: %r",
            cus_id,
            type(result),
        )
        return None

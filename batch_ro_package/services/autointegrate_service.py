# app/services/autointegrate_service.py
"""
Service for interacting with AutoIntegrate (Fleetio) API.
Provides high-level operations for managing repair orders.
"""
from __future__ import annotations

import logging
import re
from datetime import datetime, timezone, timedelta
from typing import Any, Optional
from decimal import Decimal, ROUND_HALF_UP

from app.infrastructure.autointegrate_client import AutoIntegrateClient
from app.schemas.batch_ro import BatchROConfig
from app.core.customer_fee_config import get_customer_fee_config

logger = logging.getLogger(__name__)


def round2(val) -> float:
    """Round to 2 decimal places using banker's rounding."""
    try:
        if val is None or val == "":
            return 0.0
        return float(Decimal(str(val)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
    except Exception:
        return 0.0


def normalize_qty_price(qty: float, price: float) -> tuple[int, float]:
    """
    AutoIntegrate requires integer quantities.
    If qty has decimals, multiply price by qty and set qty to 1.
    """
    try:
        qty = float(qty) if qty is not None else 1.0
        price = float(price) if price is not None else 0.0

        # If already integer, return as-is
        if abs(qty - round(qty)) < 1e-9:
            return max(1, int(round(qty))), round2(price)

        # Multiply price by qty, set qty to 1
        adjusted_price = round2(qty * price)
        return 1, adjusted_price
    except Exception:
        return 1, round2(price)


def to_iso8601_z(dt: datetime | int | float | str | None) -> str | None:
    """Convert various date formats to ISO 8601 with Z suffix."""
    if dt is None or dt == "":
        return None
    if isinstance(dt, (int, float)):
        dt_obj = datetime.fromtimestamp(float(dt), tz=timezone.utc)
    elif isinstance(dt, str):
        txt = dt
        if txt.endswith("Z"):
            txt = txt[:-1] + "+00:00"
        try:
            dt_obj = datetime.fromisoformat(txt)
        except Exception:
            return str(dt)
        if dt_obj.tzinfo is None:
            dt_obj = dt_obj.replace(tzinfo=timezone.utc)
        else:
            dt_obj = dt_obj.astimezone(timezone.utc)
    else:
        dt_obj = dt

    return dt_obj.strftime("%Y-%m-%dT%H:%M:%S.") + f"{int(dt_obj.microsecond/1000):03d}Z"


class AutoIntegrateService:
    """High-level operations for AutoIntegrate (Fleetio) API."""

    def __init__(self, client: AutoIntegrateClient):
        self.client = client

    # ========================================================================
    # Vehicle & RO Lookup
    # ========================================================================

    def lookup_vehicle(self, fleet_id: int, vin_last8: str, full_vin: Optional[str]) -> Optional[dict]:
        """Look up vehicle by last 8 of VIN."""
        if not vin_last8 or len(vin_last8) < 5:
            logger.warning(f"Invalid vin_last8: {vin_last8}")
            return None

        path = f"/Vehicles?fleetId={fleet_id}&vin={vin_last8}"
        logger.info(f"Looking up vehicle: fleet_id={fleet_id}, vin_last8={vin_last8}, full_vin={full_vin}")

        try:
            resp = self.client.request("GET", path)
            logger.info(f"Vehicle lookup response: status={resp.status_code}")

            data = resp.json() if resp.status_code == 200 else None

            if not data:
                logger.warning(f"No data returned for vehicle lookup: vin_last8={vin_last8}")
                return None

            # Handle both wrapped and unwrapped responses
            candidates = data.get("result", []) if isinstance(data, dict) else data
            if not isinstance(candidates, list):
                logger.warning(f"Unexpected response format: {type(candidates)}")
                return None

            logger.info(f"Found {len(candidates)} candidate vehicle(s)")
            if candidates:
                for i, c in enumerate(candidates):
                    logger.info(f"  Candidate {i+1}: VIN={c.get('vin')}, ID={c.get('id')}")

            # Prefer exact VIN match if full_vin provided
            if full_vin and candidates:
                for c in candidates:
                    if str(c.get("vin", "")).upper() == str(full_vin).upper():
                        logger.info(f"Found exact VIN match: {c.get('vin')}")
                        return c
                logger.warning(f"No exact VIN match found for {full_vin}")

            if candidates:
                logger.info(f"Returning first candidate: {candidates[0].get('vin')}")
                return candidates[0]

            logger.warning(f"No candidates found for vin_last8={vin_last8}")
            return None

        except Exception as e:
            logger.error(f"Vehicle lookup failed for vin={vin_last8}: {e}")
            return None

    def search_ros_by_invoice(self, invoice_number: str) -> list[dict]:
        """Search for repair orders by invoice number in both active and archive (all pages)."""
        import urllib.parse
        q = urllib.parse.quote(invoice_number, safe="")

        all_results = []

        # Search both active and archive endpoints
        base_paths = [
            f"/RepairOrders/Search/Shop?invoiceNumber={q}",
            f"/RepairOrders/Search/Shop/Archive?invoiceNumber={q}"
        ]

        try:
            logger.info(f"Searching for ROs with invoice number: {invoice_number}")

            for base_path in base_paths:
                endpoint_name = "Archive" if "Archive" in base_path else "Active"
                logger.info(f"  Searching {endpoint_name} endpoint...")

                page_number = 0
                page_size = 100  # Get more records per page
                endpoint_results = []

                try:
                    while True:
                        path = f"{base_path}&pageSize={page_size}&pageNumber={page_number}"
                        resp = self.client.request("GET", path)

                        if resp.status_code != 200:
                            logger.warning(f"  {endpoint_name} search returned status {resp.status_code}")
                            break

                        data = resp.json()
                        items = []

                        if isinstance(data, dict):
                            result = data.get("result", {})
                            items = result.get("items", [])
                            total_count = result.get("totalCount", 0)
                        elif isinstance(data, list):
                            items = data
                            total_count = len(items)

                        if items:
                            logger.info(f"  Page {page_number}: Found {len(items)} RO(s)")
                            endpoint_results.extend(items)

                            # Check if we've gotten all results
                            if len(endpoint_results) >= total_count or len(items) < page_size:
                                break

                            page_number += 1
                        else:
                            # No more results
                            break

                    if endpoint_results:
                        logger.info(f"  Total in {endpoint_name}: {len(endpoint_results)} RO(s)")
                        for item in endpoint_results:
                            ro_id = item.get("roId") or item.get("id")
                            status = item.get("status") or item.get("statusId")
                            status_name = item.get("statusName")
                            ro_invoice = item.get("invoiceNumber") or item.get("invoice") or "N/A"
                            logger.info(f"    - RO {ro_id}: invoice={ro_invoice}, status={status} ({status_name})")
                        all_results.extend(endpoint_results)
                    else:
                        logger.info(f"  No ROs found in {endpoint_name}")

                except Exception as e:
                    logger.error(f"  Error searching {endpoint_name}: {e}")
                    continue

            logger.info(f"Total found: {len(all_results)} RO(s) for invoice {invoice_number}")
            return all_results

        except Exception as e:
            logger.error(f"Search ROs by invoice failed for {invoice_number}: {e}")
            return []

    def search_ros_by_ro_id(self, ro_id: int) -> list[dict]:
        """Search for repair order summary by RO ID."""
        path = f"/RepairOrders/Search/Shop?roId={ro_id}&pageSize=10&pageNumber=0"

        try:
            resp = self.client.request("GET", path)
            if resp.status_code != 200:
                return []

            data = resp.json()
            if isinstance(data, dict):
                result = data.get("result", {})
                return result.get("items", [])
            elif isinstance(data, list):
                return data

            return []

        except Exception as e:
            logger.error(f"Search RO by ID failed for {ro_id}: {e}")
            return []

    def get_repair_order(self, ro_id: int) -> Optional[dict]:
        """Get full repair order document."""
        paths = [
            f"/api/repairorders/{ro_id}",
            f"/RepairOrders/{ro_id}",
        ]

        for path in paths:
            try:
                resp = self.client.request("GET", path)
                if resp.status_code == 200:
                    data = resp.json()
                    if isinstance(data, dict) and data:
                        # Check if response is wrapped in result
                        if "result" in data and isinstance(data["result"], dict):
                            return data["result"]
                        return data
            except Exception:
                continue

        return None

    def list_repair_orders(self, fleet_id: int, page_size: int = 10, max_pages: int = 100, status: Optional[int] = None) -> list[dict]:
        """
        List repair orders for a fleet with pagination.

        Args:
            fleet_id: Fleet ID to search
            page_size: Number of items per page
            max_pages: Maximum pages to fetch
            status: Optional status ID to filter by (e.g., 2=Awaiting Fleet Approval, 13=Requires Attention)
        """
        all_items = []
        seen_ids = set()

        # Try Shop endpoint
        for page in range(max_pages):
            # Build path with optional status filter
            path = f"/RepairOrders/Search/Shop?pageNumber={page}&pageSize={page_size}"
            if status is not None:
                path += f"&status={status}"

            try:
                resp = self.client.request("GET", path)
                if resp.status_code != 200:
                    break

                data = resp.json()
                result = data.get("result", {}) if isinstance(data, dict) else {}
                items = result.get("items", [])

                if not items:
                    break

                # Deduplicate by roId
                added = 0
                for item in items:
                    ro_id = item.get("roId") or item.get("id")
                    if ro_id and str(ro_id) not in seen_ids:
                        seen_ids.add(str(ro_id))
                        all_items.append(item)
                        added += 1

                if added == 0:
                    break

            except Exception as e:
                logger.error(f"Error fetching page {page}: {e}")
                break

        return all_items

    # ========================================================================
    # Status Checking
    # ========================================================================

    @staticmethod
    def is_cancelled_status(ro: dict) -> bool:
        """Check if RO is cancelled."""
        status_name = str(ro.get("statusName", "")).lower()
        if "cancel" in status_name:
            return True

        try:
            status = int(ro.get("status", 0))
            return status in {5, 17}  # Known cancelled codes
        except Exception:
            return False

    def get_ro_status(self, ro_id: int) -> Optional[str]:
        """Get RO status as string: awaiting_approval, approved, cancelled, or unknown."""
        ro = self.get_repair_order(ro_id)
        if not ro:
            return None

        if self.is_cancelled_status(ro):
            return "cancelled"

        status = ro.get("status")
        if status == 2:
            return "awaiting_approval"
        elif status and status >= 3:
            return "approved"

        return "unknown"

    # ========================================================================
    # RO Creation
    # ========================================================================

    def create_repair_order(self, workorder: dict) -> int:
        """Create repair order and return RO ID."""
        path = "/RepairOrders?skipDuplicateCheck=true"

        try:
            resp = self.client.request("POST", path, json=workorder)

            if resp.status_code < 200 or resp.status_code >= 300:
                raise RuntimeError(f"Failed to create RO: HTTP {resp.status_code}")

            data = resp.json()

            # Extract RO ID from response
            if isinstance(data, dict):
                if "result" in data:
                    return int(data["result"])
                if "id" in data:
                    return int(data["id"])

            # Try Location header
            location = resp.headers.get("Location", "")
            if location:
                ro_id_str = location.rstrip("/").split("/")[-1]
                if ro_id_str.isdigit():
                    return int(ro_id_str)

            raise RuntimeError(f"Could not extract RO ID from response: {data}")

        except Exception as e:
            logger.error(f"Failed to create RO: {e}")
            raise

    def post_items(self, ro_id: int, items_payload: dict) -> dict:
        """Post items (parts, labor, fees) to repair order."""
        path = f"/RepairOrders/{ro_id}/items"

        try:
            resp = self.client.request("POST", path, json=items_payload)
            if resp.status_code >= 200 and resp.status_code < 300:
                return resp.json() if resp.text else {"status": "ok"}
            else:
                error_detail = resp.text[:500] if resp.text else "No response body"
                logger.error(f"Failed to post items for RO {ro_id}: HTTP {resp.status_code} - {error_detail}")
                return {"error": f"HTTP {resp.status_code}", "detail": error_detail}

        except Exception as e:
            logger.error(f"Failed to post items for RO {ro_id}: {e}")
            return {"error": str(e)}

    def post_notes(self, ro_id: int, notes: list[dict | str]) -> dict:
        """Post notes to repair order."""
        path = f"/Notes/RepairOrders/{ro_id}"
        posted = 0
        failed = 0

        # Deduplicate notes by text
        seen = set()
        for note in notes:
            if isinstance(note, dict):
                txt = str(note.get("text", "")).strip()
            else:
                txt = str(note).strip()

            if not txt or txt in seen:
                continue
            seen.add(txt)

            payload = {"note": txt, "confidential": False}

            try:
                resp = self.client.request("POST", path, json=payload)
                if resp.status_code >= 200 and resp.status_code < 300:
                    posted += 1
                else:
                    failed += 1
            except Exception:
                failed += 1

        return {"posted": posted, "failed": failed}

    def submit_to_fleet(self, ro_id: int, taxes: list[dict]) -> dict:
        """Submit repair order to fleet for approval."""
        path = f"/RepairOrders/{ro_id}/SubmitToFleet"

        # Build payload with future completion date
        dt = datetime.now(timezone.utc) + timedelta(hours=1)
        payload = {
            "estimatedCompletionDateTime": to_iso8601_z(dt),
            "taxes": taxes or [{"type": 1, "amount": 0.0}],
        }

        try:
            resp = self.client.request("PATCH", path, json=payload)
            return {
                "status": resp.status_code,
                "success": resp.status_code >= 200 and resp.status_code < 300,
            }

        except Exception as e:
            logger.error(f"Failed to submit RO {ro_id} to fleet: {e}")
            return {"status": None, "success": False, "error": str(e)}

    # ========================================================================
    # RO Cancellation
    # ========================================================================

    def cancel_repair_order(self, ro_id: int, reason: str, reason_id: int = 6) -> dict:
        """Cancel repair order."""
        path = f"/RepairOrders/{ro_id}/Cancel"
        payload = {"note": reason, "roCancellationReasonId": reason_id}

        try:
            logger.info(f"Cancelling RO {ro_id} with payload: {payload}")
            resp = self.client.request("PATCH", path, json=payload)
            success = resp.status_code >= 200 and resp.status_code < 300

            logger.info(f"Cancel RO {ro_id} response: status={resp.status_code}")

            # Log response body for debugging
            try:
                resp_body = resp.text
                if resp_body:
                    logger.info(f"Cancel RO {ro_id} response body: {resp_body[:500]}")
            except:
                pass

            if not success:
                logger.warning(f"Cancel RO {ro_id} failed with status {resp.status_code}")

            return {
                "success": success,
                "status": resp.status_code,
                "ro_id": ro_id,
                "response": resp.text if resp.text else None,
            }

        except Exception as e:
            logger.error(f"Failed to cancel RO {ro_id}: {e}", exc_info=True)
            return {
                "success": False,
                "status": None,
                "ro_id": ro_id,
                "error": str(e),
            }

    def verify_cancellation(self, ro_id: int) -> dict:
        """Verify that repair order was cancelled."""
        ro = self.get_repair_order(ro_id)

        if ro:
            is_cancelled = self.is_cancelled_status(ro)
            return {
                "ro_id": ro_id,
                "isCancelled": is_cancelled,
                "status": ro.get("status"),
                "statusName": ro.get("statusName", ""),
                "found": True,
            }

        # Try search as fallback
        search_results = self.search_ros_by_ro_id(ro_id)
        if search_results:
            first = search_results[0]
            return {
                "ro_id": ro_id,
                "isCancelled": self.is_cancelled_status(first),
                "status": first.get("status"),
                "statusName": first.get("statusName", ""),
                "found": True,
            }

        return {
            "ro_id": ro_id,
            "isCancelled": False,
            "found": False,
            "error": "RO not found",
        }

    # ========================================================================
    # Payload Building (Excede -> AutoIntegrate)
    # ========================================================================

    @staticmethod
    def build_workorder_from_headers(
        headers: list,
        config: BatchROConfig,
        vehicle_id: int,
        vehicle_vin: str,
    ) -> dict:
        """Build AutoIntegrate workorder payload from Excede headers."""
        # Use first header for basic info
        h = headers[0] if headers else {}

        # Compute lifecycle dates (24h ago for arrival, 22h ago for start)
        # Round to the nearest hour (e.g., 4:00:00 instead of 4:55:44)
        now = datetime.now(timezone.utc)
        now_rounded = now.replace(minute=0, second=0, microsecond=0)

        vehicle_arrival = now_rounded - timedelta(hours=24)
        started_at = now_rounded - timedelta(hours=22)

        vehicle_arrival_iso = to_iso8601_z(vehicle_arrival.timestamp())
        started_at_iso = to_iso8601_z(started_at.timestamp())

        # Get invoice number from header
        invoice_number = getattr(h, "invoice_sls_id", None)
        if not invoice_number or isinstance(invoice_number, type(None)):
            from excede_sdk.excede_api_client.types import Unset
            if isinstance(invoice_number, Unset):
                invoice_number = ""

        logger.info(f"Building workorder with invoice number: {invoice_number}")

        return {
            "fleetId": config.fleet_id,
            "vehicle": {
                "id": vehicle_id,
                "vin": vehicle_vin,
                "odometer": getattr(h, "odom_out", None),
                "engineHours": getattr(h, "hrs_engine", None),
                "towed": False,
            },
            "lifecycle": {
                "startedAt": started_at_iso,
                "vehicleArrival": vehicle_arrival_iso,
            },
            "billing": {
                "invoiceNumber": invoice_number,
                "paymentTypeId": 3,
            },
            "shop": {
                "contactName": config.contact_name,
                "callBackPhone": {
                    "number": config.phone,
                    "extension": config.phone_ext or "",
                },
            },
            "driver": {
                "isWaiting": bool(getattr(h, "wait", False)),
            },
        }

    @staticmethod
    def build_items_from_excede_data(
        headers: list,
        operations: list,
        items: list,
        config: BatchROConfig,
        customer_id: str = None,
    ) -> dict:
        """Build items payload (parts, labor, fees) from Excede operations and items."""
        parts = []
        labors = []
        fees = []

        # Get first header for amounts
        first_header = headers[0] if headers else None

        # Group items by operation
        items_by_ops = {}
        for item in items:
            ops_id = getattr(item, "ops_id", None)
            if ops_id:
                items_by_ops.setdefault(ops_id, []).append(item)

        # Log grouping info
        logger.info(f"Processing {len(items)} items grouped into {len(items_by_ops)} operations")
        if items_by_ops:
            sample_ops_id = list(items_by_ops.keys())[0]
            logger.info(f"Sample: Operation {sample_ops_id} has {len(items_by_ops[sample_ops_id])} items")

        # Map operation IDs to job IDs for service code mapping
        ops_to_job = {}
        for op in operations:
            ops_id = getattr(op, "ops_id", None)
            job_id = getattr(op, "job_id", None)
            if ops_id:
                ops_to_job[ops_id] = job_id

        # Drop types: core credit and misc types we don't want
        drop_types = {593, 596, 599}
        parts_types = set(config.itmtyp_part or [591, 597, 598])
        labor_types = set(config.itmtyp_labor or [590, 595])
        fee_types = set(config.itmtyp_fee or [594])

        for ops_id, op_items in items_by_ops.items():
            # Get service code for this operation
            job_id = ops_to_job.get(ops_id)
            service_code = (config.job_service_map or {}).get(str(job_id), config.default_service_code_id)

            for item in op_items:
                itm_typ = getattr(item, "itm_typ", None)
                if itm_typ in drop_types:
                    continue

                if itm_typ in parts_types:
                    # Part
                    raw_pn = str(getattr(item, "sv_itm", "") or "")
                    # Clean part number (drop 170D/ prefix pattern)
                    clean_pn = re.sub(r"^\d{3}[A-Za-z]/", "", raw_pn)

                    qty_raw = getattr(item, "qty_ship", 1) or 1
                    price_raw = round2(getattr(item, "amt_price", 0) or 0)
                    qty, price = normalize_qty_price(qty_raw, price_raw)

                    parts.append({
                        "serviceCodeId": service_code,
                        "cause": config.cause_id,
                        "pricing": {"unitCost": price, "quantity": qty},
                        "partNumber": clean_pn,
                        "partName": getattr(item, "des", ""),
                    })

                elif itm_typ in labor_types:
                    # Labor
                    hrs_bill = float(getattr(item, "hrs_bill", 0) or 0)
                    rate = round2(getattr(item, "amt_price", 0) or config.labor_rate)

                    if hrs_bill <= 0:
                        time_out = 1.0
                        rate_out = rate
                    else:
                        # Check if time is in tenths
                        if abs(round(hrs_bill * 10) - (hrs_bill * 10)) < 1e-9:
                            time_out = float(round(hrs_bill, 1))
                            rate_out = rate
                        else:
                            # Roll time into rate
                            time_out = 1.0
                            rate_out = round2(rate * hrs_bill)

                    qty, rate_final = normalize_qty_price(1, rate_out)

                    labors.append({
                        "serviceCodeId": service_code,
                        "cause": config.cause_id,
                        "correction": config.correction_id,
                        "pricing": {"quantity": qty, "rate": rate_final, "time": time_out},
                    })

                elif itm_typ in fee_types:
                    # Fee
                    qty_raw = getattr(item, "qty_ship", 1) or 1
                    price_raw = round2(getattr(item, "amt_price", 0) or 0)
                    qty, price = normalize_qty_price(qty_raw, price_raw)

                    fees.append({
                        "serviceCodeId": service_code,
                        "cause": config.cause_id,
                        "pricing": {"unitCost": price, "quantity": qty},
                        "feeName": getattr(item, "des", ""),
                    })

        # Add additional fees from header
        if first_header and config.add_payment_fee:
            # Get customer-specific fee rates
            fee_config = get_customer_fee_config()
            customer_payment_fee_rate = fee_config.get_payment_fee_rate(customer_id) if customer_id else config.payment_fee_rate
            customer_ai_transaction_fee = fee_config.get_ai_transaction_fee(customer_id) if customer_id else config.ai_transaction_fee

            logger.info(f"Using customer-specific fees for customer {customer_id}: payment_fee_rate={customer_payment_fee_rate}, ai_transaction_fee={customer_ai_transaction_fee}")

            # Use default service code for additional fees
            default_service_code = config.default_service_code_id

            # 1. Shop supplies from Excede header
            shop_supplies = round2(getattr(first_header, "amt_supplies", 0) or 0)
            if shop_supplies > 0:
                fees.append({
                    "serviceCodeId": default_service_code,
                    "cause": config.cause_id,
                    "pricing": {"unitCost": shop_supplies, "quantity": 1},
                    "feeName": "Shop Supplies",
                })
                logger.info(f"Added shop supplies fee: ${shop_supplies}")

            # 2. Get tax amount first
            amt_tax_1 = round2(getattr(first_header, "amt_tax_1", 0) or 0)
            amt_tax_2 = round2(getattr(first_header, "amt_tax_2", 0) or 0)
            tax_amount = amt_tax_1 + amt_tax_2

            # 3. Add AI Transaction Fee first (AutoIntegrate includes this in their payment fee calculation)
            fees.append({
                "serviceCodeId": default_service_code,
                "cause": config.cause_id,
                "pricing": {"unitCost": customer_ai_transaction_fee, "quantity": 1},
                "feeName": "AI Transaction Fee",
            })

            # 4. Calculate subtotal INCLUDING tax and AI Transaction Fee (if configured)
            parts_total = sum(p["pricing"]["unitCost"] * p["pricing"]["quantity"] for p in parts)
            # Labor total: rate × time × quantity (AutoIntegrate multiplies all three)
            labor_total = sum(l["pricing"]["rate"] * l["pricing"]["time"] * l["pricing"]["quantity"] for l in labors)
            fees_total = sum(f["pricing"]["unitCost"] * f["pricing"]["quantity"] for f in fees)

            subtotal = parts_total + labor_total + fees_total
            if config.include_tax_in_fee:
                subtotal += tax_amount

            logger.info(f"Parts: ${parts_total}, Labor: ${labor_total}, Fees so far: ${fees_total}, Tax: ${tax_amount}")
            logger.info(f"Subtotal before Electronic Payment Fee: ${subtotal} (include_tax_in_fee={config.include_tax_in_fee})")

            # 5. Calculate Electronic Payment Fee (recursive)
            # This covers what AutoIntegrate will charge us
            # If fee = rate * (subtotal + fee), then fee = rate * subtotal / (1 - rate)
            electronic_payment_fee = round2(subtotal * customer_payment_fee_rate / (1 - customer_payment_fee_rate))

            if electronic_payment_fee > 0:
                fees.append({
                    "serviceCodeId": default_service_code,
                    "cause": config.cause_id,
                    "pricing": {"unitCost": electronic_payment_fee, "quantity": 1},
                    "feeName": "Electronic Payment Fee",
                })
                logger.info(f"Added {customer_payment_fee_rate*100}% Electronic Payment Fee: ${electronic_payment_fee}")

        # Extract tax amounts for use in submit step
        tax_amount = 0.0
        if first_header:
            amt_tax_1 = round2(getattr(first_header, "amt_tax_1", 0) or 0)
            amt_tax_2 = round2(getattr(first_header, "amt_tax_2", 0) or 0)
            tax_amount = amt_tax_1 + amt_tax_2
            logger.info(f"Total tax from Excede: ${tax_amount} (tax1={amt_tax_1}, tax2={amt_tax_2})")

        return {"parts": parts, "labors": labors, "fees": fees, "tax_amount": tax_amount}

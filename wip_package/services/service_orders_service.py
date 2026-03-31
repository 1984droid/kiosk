from __future__ import annotations

from datetime import date
from typing import Any, Dict, List, Tuple

from excede_sdk.excede_api_client.models.svsls import SVSLS
from excede_sdk.excede_api_client.types import Unset

from app.infrastructure.excede_client import ExcedeGateway
from app.mappers.service_orders import (
    excede_svsls_to_header_dto,
    header_to_summary,
    excede_svslsops_to_operation_dto,
    excede_svslsitm_to_item_dto,
    operation_dto_to_summary,
    item_dto_to_summary,
)
from app.schemas.service_orders import (
    ServiceOrderSummary,
    ServiceOrderOperationSummary,
    ServiceOrderItemSummary,
    ServiceOrderOperationWithItems,
    ServiceOrderDetail,
)
from app.services.meta_service import MetaService


class ServiceOrdersService:
    def __init__(self, gateway: ExcedeGateway, meta: MetaService) -> None:
        self._gateway = gateway
        self._meta = meta

    # ------------------------------------------------------------------ #
    # OPEN ORDERS (header level)
    # ------------------------------------------------------------------ #

    def list_open_orders(
        self,
        branch_id: str | None = None,
        created_from: date | None = None,
        limit: int = 200,
        fetch_all: bool = False,
    ) -> List[ServiceOrderSummary]:
        """
        Return open service orders (Posted == 0), optionally filtered by branch
        and created_from.

        We let Excede handle "Posted" + "BrnId" filtering in the WHERE.

        Args:
            branch_id: Optional branch filter
            created_from: Optional date filter
            limit: Maximum number of results (when fetch_all=False)
            fetch_all: If True, fetch all results across multiple pages ignoring limit
        """

        where_parts = ['Posted eq 0']
        if branch_id:
            where_parts.append(f'BrnId eq "{branch_id}"')

        where = " and ".join(where_parts)

        rows: list[SVSLS] = self._gateway.search_service_order_headers(
            where=where,
            order_by="DateOpen desc",
            limit=limit,
            fetch_all=fetch_all,
        )

        branches = self._meta.get_branches()
        branch_name_by_id = {b.id: b.name for b in branches}
        status_label_lookup = self._meta.status_label_for
        employee_name_lookup = self._meta.employee_name_for

        summaries: list[ServiceOrderSummary] = []

        for r in rows:
            header_dto = excede_svsls_to_header_dto(r)

            brn_name = branch_name_by_id.get(header_dto.branch_id or "", None)
            writer_name = (
                employee_name_lookup(header_dto.emp_id_writer)
                if header_dto.emp_id_writer
                else None
            )

            summary = header_to_summary(
                header_dto,
                branch_name=brn_name,
                writer_name=writer_name,
                status_label_lookup=status_label_lookup,
            )

            if created_from and summary.dates.created:
                if summary.dates.created.date() < created_from:
                    continue

            summaries.append(summary)

        return summaries

    # ------------------------------------------------------------------ #
    # DEBUG – raw SVSLS samples
    # ------------------------------------------------------------------ #

    def debug_search_samples(
        self,
        branch_id: str | None = None,
        limit: int = 10,
    ) -> dict[str, Any]:
        """Debug helper: show how simple WHERE clauses behave against SVSLS."""

        cases: Dict[str, str] = {
            "no_where": "",
            "posted_open": "Estimate eq 0 and Posted eq 0",
        }
        if branch_id:
            cases["posted_open_branch"] = f'Estimate eq 0 and Posted eq 0 and BrnId eq "{branch_id}"'

        results: dict[str, Any] = {}

        for name, where in cases.items():
            rows = self._gateway.search_service_order_headers(
                where=where,
                order_by=None,
                limit=limit,
            )
            results[name] = {
                "where": where,
                "row_count": len(rows),
                "sample": [r.to_dict() for r in rows],
            }

        return results

    # ------------------------------------------------------------------ #
    # INTERNAL – resolve header & SlsId used by ops/items
    # ------------------------------------------------------------------ #

    def _find_header_by_key(self, order_key: str) -> SVSLS | None:
        """Find header row by Id or InvoiceSlsId.

        order_key can be either:
          - Id (e.g. 'RA170002235')
          - InvoiceSlsId (e.g. 'RA170002235:01')
        """
        rows = self._gateway.search_service_order_headers(
            where=f'Id eq "{order_key}"',
            order_by=None,
            limit=1,
        )
        if rows:
            return rows[0]

        rows = self._gateway.search_service_order_headers(
            where=f'InvoiceSlsId eq "{order_key}"',
            order_by=None,
            limit=1,
        )
        if rows:
            return rows[0]

        return None

    def _resolve_ops_for_header(
        self,
        header: SVSLS,
        order_key: str,
    ) -> tuple[list[ServiceOrderOperationSummary], str | None]:
        """Determine which SlsId operations/items use and load operations.

        We try candidates in this order:
          1) header.invoice_sls_id (if present)
          2) header.id
          3) the incoming order_key
        The first candidate that returns any operations wins.
        """
        candidates: list[str] = []

        inv = getattr(header, "invoice_sls_id", None)
        if not isinstance(inv, Unset) and inv:
            candidates.append(str(inv))

        hdr_id = getattr(header, "id", None)
        if not isinstance(hdr_id, Unset) and hdr_id:
            val = str(hdr_id)
            if val not in candidates:
                candidates.append(val)

        if order_key not in candidates:
            candidates.append(order_key)

        chosen_sls_id: str | None = None
        ops_summaries: list[ServiceOrderOperationSummary] = []

        employee_name_lookup = self._meta.employee_name_for
        status_label_lookup = self._meta.status_label_for

        for candidate in candidates:
            rows = self._gateway.search_service_order_operations(
                where=f'SlsId eq "{candidate}"',
                order_by="OpsId",
                limit=500,
            )
            if rows:
                chosen_sls_id = candidate

                op_dtos = [excede_svslsops_to_operation_dto(r) for r in rows]
                ops_summaries = [
                    operation_dto_to_summary(
                        op,
                        employee_name_lookup=employee_name_lookup,
                        status_label_lookup=status_label_lookup,
                    )
                    for op in op_dtos
                ]
                break

        if chosen_sls_id is None and candidates:
            chosen_sls_id = candidates[0]

        return ops_summaries, chosen_sls_id

    # ------------------------------------------------------------------ #
    # OPERATIONS (jobs)
    # ------------------------------------------------------------------ #

    def list_operations_for_order(
        self,
        order_key: str,
    ) -> list[ServiceOrderOperationSummary]:
        """All operations/jobs for a given order key.

        order_key can be header Id or InvoiceSlsId.
        """
        header = self._find_header_by_key(order_key)
        if header is None:
            return []

        ops, _ = self._resolve_ops_for_header(header, order_key)
        return ops

    # ------------------------------------------------------------------ #
    # ITEMS (lines)
    # ------------------------------------------------------------------ #

    def list_items_for_operation(
        self,
        order_key: str,
        ops_id: int,
    ) -> list[ServiceOrderItemSummary]:
        """All items for a specific operation (order_key + OpsId)."""

        header = self._find_header_by_key(order_key)
        if header is None:
            return []

        _, sls_id = self._resolve_ops_for_header(header, order_key)
        if not sls_id:
            return []

        where = f'SlsId eq "{sls_id}" and OpsId eq {ops_id}'

        rows = self._gateway.search_service_order_items(
            where=where,
            order_by="Id",
            limit=500,
        )

        employee_name_lookup = self._meta.employee_name_for
        item_dtos = [excede_svslsitm_to_item_dto(r) for r in rows]
        return [
            item_dto_to_summary(dto, employee_name_lookup=employee_name_lookup)
            for dto in item_dtos
        ]

    def list_items_for_order(
        self,
        order_key: str,
    ) -> list[ServiceOrderItemSummary]:
        """All items across all operations for a given order."""

        header = self._find_header_by_key(order_key)
        if header is None:
            return []

        _, sls_id = self._resolve_ops_for_header(header, order_key)
        if not sls_id:
            return []

        rows = self._gateway.search_service_order_items(
            where=f'SlsId eq "{sls_id}"',
            order_by="OpsId, Id",
            limit=1000,
        )

        employee_name_lookup = self._meta.employee_name_for
        item_dtos = [excede_svslsitm_to_item_dto(r) for r in rows]
        return [
            item_dto_to_summary(dto, employee_name_lookup=employee_name_lookup)
            for dto in item_dtos
        ]

    # ------------------------------------------------------------------ #
    # FULL DETAIL VIEW
    # ------------------------------------------------------------------ #

    def get_order_detail(
        self,
        order_key: str,
    ) -> ServiceOrderDetail | None:
        """Full detail for a single service order (header + ops + items)."""

        header = self._find_header_by_key(order_key)
        if header is None:
            return None

        branches = self._meta.get_branches()
        branch_name_by_id = {b.id: b.name for b in branches}
        employee_name_lookup = self._meta.employee_name_for
        status_label_lookup = self._meta.status_label_for

        header_dto = excede_svsls_to_header_dto(header)

        brn_name = branch_name_by_id.get(header_dto.branch_id or "", None)
        writer_name = (
            employee_name_lookup(header_dto.emp_id_writer)
            if header_dto.emp_id_writer
            else None
        )

        header_summary = header_to_summary(
            header_dto,
            branch_name=brn_name,
            writer_name=writer_name,
            status_label_lookup=status_label_lookup,
        )

        ops, sls_id = self._resolve_ops_for_header(header, order_key)

        items: list[ServiceOrderItemSummary] = []
        if sls_id:
            itm_rows = self._gateway.search_service_order_items(
                where=f'SlsId eq "{sls_id}"',
                order_by="OpsId, Id",
                limit=1000,
            )
            item_dtos = [excede_svslsitm_to_item_dto(r) for r in itm_rows]
            items = [
                item_dto_to_summary(dto, employee_name_lookup=employee_name_lookup)
                for dto in item_dtos
            ]

        items_by_key: dict[tuple[str, int], list[ServiceOrderItemSummary]] = {}
        for item in items:
            if item.sls_id is None or item.ops_id is None:
                continue
            key = (item.sls_id, item.ops_id)
            items_by_key.setdefault(key, []).append(item)

        ops_with_items: list[ServiceOrderOperationWithItems] = []
        for op in ops:
            if op.sls_id is None or op.ops_id is None:
                continue
            key = (op.sls_id, op.ops_id)
            ops_with_items.append(
                ServiceOrderOperationWithItems(
                    operation=op,
                    items=items_by_key.get(key, []),
                )
            )

        return ServiceOrderDetail(
            header=header_summary,
            operations=ops_with_items,
        )

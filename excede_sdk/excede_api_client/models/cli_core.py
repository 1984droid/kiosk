
# cli_core.py
from __future__ import annotations

import json
from typing import Optional

import typer
from rich import print as rprint
from rich.console import Console

from excede_sdk.excede_api_client.models import DbSearchCriteria
from .client_core_helpers import CoreHelpers
from excede_sdk.cli import get_sdk, _items_total, _coerce_mapping  # reuse your existing CLI utilities

console = Console()
core_app = typer.Typer(help="Core banks (part/customer/vendor)")

# ---------- Common helper ----------
def _build_criteria(where: str, limit: int, order_by: Optional[str]):
    # Your main CLI used DbSearchCriteria(where=..., limit=..., order_by=...)
    # The excede_api_client model also supports these exact field names via aliasing.
    return DbSearchCriteria(where=where, limit=limit, order_by=order_by)

# ---------- PTCOR (on-hand Excede-Backend by part) ----------
@core_app.command("part-get")
def core_part_get(prt_id: str, json_out: bool = typer.Option(False, "--json")):
    """GET /api/part_core/{PrtId}"""
    sdk = get_sdk()
    core = CoreHelpers(sdk)
    try:
        obj = core.get_part_core(prt_id)
    except Exception as e:
        rprint(f"[red]Error:[/red] {e}")
        raise typer.Exit(1)

    if json_out:
        rprint(json.dumps(_coerce_mapping(obj), ensure_ascii=False, indent=2))
    else:
        rprint(obj)

@core_app.command("part-search")
def core_part_search(
    where: str = typer.Argument(..., metavar="WHERE"),
    limit: int = typer.Option(50, "--limit"),
    order_by: Optional[str] = typer.Option(None, "--order-by"),
    json_out: bool = typer.Option(False, "--json"),
):
    """POST /api/search/part_core"""
    sdk = get_sdk()
    core = CoreHelpers(sdk)
    criteria = _build_criteria(where, limit, order_by)
    try:
        result = core.search_part_core(criteria)
        items, total = _items_total(result)
    except Exception as e:
        rprint(f"[red]Search error:[/red] {e}\n[yellow]WHERE sent:[/yellow] {where}")
        raise typer.Exit(1)

    if json_out:
        payload = {"total": total, "count": len(items), "items": [_coerce_mapping(x) for x in items]}
        rprint(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    from excede_sdk.cli import _print_items_table
    console.print(f"\n[green]Found {len(items)} items[/green]" + (f" (total: {total})" if total is not None else ""))
    console.print(f"[yellow]WHERE:[/yellow] {where}\n")
    if items:
        _print_items_table(items[:50], title="PTCOR (On-hand Core Bank)")

# ---------- PTCORCUS (customer Excede-Backend bank) ----------
@core_app.command("cust-get")
def core_customer_get(itm_id: int, json_out: bool = typer.Option(False, "--json")):
    """GET /api/part_customer_core/{ItmId}"""
    sdk = get_sdk()
    core = CoreHelpers(sdk)
    try:
        obj = core.get_customer_core(itm_id)
    except Exception as e:
        rprint(f"[red]Error:[/red] {e}")
        raise typer.Exit(1)

    if json_out:
        rprint(json.dumps(_coerce_mapping(obj), ensure_ascii=False, indent=2))
    else:
        rprint(obj)

@core_app.command("cust-search")
def core_customer_search(
    where: str = typer.Argument(..., metavar="WHERE"),
    limit: int = typer.Option(50, "--limit"),
    order_by: Optional[str] = typer.Option(None, "--order-by"),
    json_out: bool = typer.Option(False, "--json"),
):
    """POST /api/search/part_customer_core"""
    sdk = get_sdk()
    core = CoreHelpers(sdk)
    criteria = _build_criteria(where, limit, order_by)
    try:
        result = core.search_customer_core(criteria)
        items, total = _items_total(result)
    except Exception as e:
        rprint(f"[red]Search error:[/red] {e}\n[yellow]WHERE sent:[/yellow] {where}")
        raise typer.Exit(1)

    if json_out:
        payload = {"total": total, "count": len(items), "items": [_coerce_mapping(x) for x in items]}
        rprint(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    from excede_sdk.cli import _print_items_table
    console.print(f"\n[green]Found {len(items)} items[/green]" + (f" (total: {total})" if total is not None else ""))
    console.print(f"[yellow]WHERE:[/yellow] {where}\n")
    if items:
        _print_items_table(items[:50], title="PTCORCUS (Customer Core Bank)")

# ---------- PTCORVEN (vendor Excede-Backend bank) ----------
@core_app.command("ven-get")
def core_vendor_get(itm_id: int, json_out: bool = typer.Option(False, "--json")):
    """GET /api/part_vendor_core/{ItmId}"""
    sdk = get_sdk()
    core = CoreHelpers(sdk)
    try:
        obj = core.get_vendor_core(itm_id)
    except Exception as e:
        rprint(f"[red]Error:[/red] {e}")
        raise typer.Exit(1)

    if json_out:
        rprint(json.dumps(_coerce_mapping(obj), ensure_ascii=False, indent=2))
    else:
        rprint(obj)

@core_app.command("ven-search")
def core_vendor_search(
    where: str = typer.Argument(..., metavar="WHERE"),
    limit: int = typer.Option(50, "--limit"),
    order_by: Optional[str] = typer.Option(None, "--order-by"),
    json_out: bool = typer.Option(False, "--json"),
):
    """POST /api/search/part_vendor_core"""
    sdk = get_sdk()
    core = CoreHelpers(sdk)
    criteria = _build_criteria(where, limit, order_by)
    try:
        result = core.search_vendor_core(criteria)
        items, total = _items_total(result)
    except Exception as e:
        rprint(f"[red]Search error:[/red] {e}\n[yellow]WHERE sent:[/yellow] {where}")
        raise typer.Exit(1)

    if json_out:
        payload = {"total": total, "count": len(items), "items": [_coerce_mapping(x) for x in items]}
        rprint(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    from excede_sdk.cli import _print_items_table
    console.print(f"\n[green]Found {len(items)} items[/green]" + (f" (total: {total})" if total is not None else ""))
    console.print(f"[yellow]WHERE:[/yellow] {where}\n")
    if items:
        _print_items_table(items[:50], title="PTCORVEN (Vendor Core Bank)")

# If executed directly, expose a small Typer app with only the Excede-Backend commands
if __name__ == "__main__":
    typer.run(lambda: None)  # no root command

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PermissionDetail")


@_attrs_define
class PermissionDetail:
    admin: bool | Unset = UNSET
    mapping: bool | Unset = UNSET
    disclaimer: bool | Unset = UNSET
    at_px_ref: bool | Unset = UNSET
    kpi_admin: bool | Unset = UNSET
    kpi_financial_summary: bool | Unset = UNSET
    kpi_dashboards: bool | Unset = UNSET
    kpi_body_shop: bool | Unset = UNSET
    kpi_branch: bool | Unset = UNSET
    kpi_company: bool | Unset = UNSET
    kpi_lease_rental: bool | Unset = UNSET
    kpi_parts: bool | Unset = UNSET
    kpi_service: bool | Unset = UNSET
    kpi_default_dashboard: bool | Unset = UNSET
    kpi_balance_sheet: bool | Unset = UNSET
    kpi_income_statement: bool | Unset = UNSET
    kpi_combined_sales: bool | Unset = UNSET
    kpi_new_sales: bool | Unset = UNSET
    kpi_used_sales: bool | Unset = UNSET
    home_branch_only: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        admin = self.admin

        mapping = self.mapping

        disclaimer = self.disclaimer

        at_px_ref = self.at_px_ref

        kpi_admin = self.kpi_admin

        kpi_financial_summary = self.kpi_financial_summary

        kpi_dashboards = self.kpi_dashboards

        kpi_body_shop = self.kpi_body_shop

        kpi_branch = self.kpi_branch

        kpi_company = self.kpi_company

        kpi_lease_rental = self.kpi_lease_rental

        kpi_parts = self.kpi_parts

        kpi_service = self.kpi_service

        kpi_default_dashboard = self.kpi_default_dashboard

        kpi_balance_sheet = self.kpi_balance_sheet

        kpi_income_statement = self.kpi_income_statement

        kpi_combined_sales = self.kpi_combined_sales

        kpi_new_sales = self.kpi_new_sales

        kpi_used_sales = self.kpi_used_sales

        home_branch_only = self.home_branch_only

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if admin is not UNSET:
            field_dict["Admin"] = admin
        if mapping is not UNSET:
            field_dict["Mapping"] = mapping
        if disclaimer is not UNSET:
            field_dict["Disclaimer"] = disclaimer
        if at_px_ref is not UNSET:
            field_dict["ATPxRef"] = at_px_ref
        if kpi_admin is not UNSET:
            field_dict["KpiAdmin"] = kpi_admin
        if kpi_financial_summary is not UNSET:
            field_dict["KpiFinancialSummary"] = kpi_financial_summary
        if kpi_dashboards is not UNSET:
            field_dict["KpiDashboards"] = kpi_dashboards
        if kpi_body_shop is not UNSET:
            field_dict["KpiBodyShop"] = kpi_body_shop
        if kpi_branch is not UNSET:
            field_dict["KpiBranch"] = kpi_branch
        if kpi_company is not UNSET:
            field_dict["KpiCompany"] = kpi_company
        if kpi_lease_rental is not UNSET:
            field_dict["KpiLeaseRental"] = kpi_lease_rental
        if kpi_parts is not UNSET:
            field_dict["KpiParts"] = kpi_parts
        if kpi_service is not UNSET:
            field_dict["KpiService"] = kpi_service
        if kpi_default_dashboard is not UNSET:
            field_dict["KpiDefaultDashboard"] = kpi_default_dashboard
        if kpi_balance_sheet is not UNSET:
            field_dict["KpiBalanceSheet"] = kpi_balance_sheet
        if kpi_income_statement is not UNSET:
            field_dict["KpiIncomeStatement"] = kpi_income_statement
        if kpi_combined_sales is not UNSET:
            field_dict["KpiCombinedSales"] = kpi_combined_sales
        if kpi_new_sales is not UNSET:
            field_dict["KpiNewSales"] = kpi_new_sales
        if kpi_used_sales is not UNSET:
            field_dict["KpiUsedSales"] = kpi_used_sales
        if home_branch_only is not UNSET:
            field_dict["HomeBranchOnly"] = home_branch_only

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        admin = d.pop("Admin", UNSET)

        mapping = d.pop("Mapping", UNSET)

        disclaimer = d.pop("Disclaimer", UNSET)

        at_px_ref = d.pop("ATPxRef", UNSET)

        kpi_admin = d.pop("KpiAdmin", UNSET)

        kpi_financial_summary = d.pop("KpiFinancialSummary", UNSET)

        kpi_dashboards = d.pop("KpiDashboards", UNSET)

        kpi_body_shop = d.pop("KpiBodyShop", UNSET)

        kpi_branch = d.pop("KpiBranch", UNSET)

        kpi_company = d.pop("KpiCompany", UNSET)

        kpi_lease_rental = d.pop("KpiLeaseRental", UNSET)

        kpi_parts = d.pop("KpiParts", UNSET)

        kpi_service = d.pop("KpiService", UNSET)

        kpi_default_dashboard = d.pop("KpiDefaultDashboard", UNSET)

        kpi_balance_sheet = d.pop("KpiBalanceSheet", UNSET)

        kpi_income_statement = d.pop("KpiIncomeStatement", UNSET)

        kpi_combined_sales = d.pop("KpiCombinedSales", UNSET)

        kpi_new_sales = d.pop("KpiNewSales", UNSET)

        kpi_used_sales = d.pop("KpiUsedSales", UNSET)

        home_branch_only = d.pop("HomeBranchOnly", UNSET)

        permission_detail = cls(
            admin=admin,
            mapping=mapping,
            disclaimer=disclaimer,
            at_px_ref=at_px_ref,
            kpi_admin=kpi_admin,
            kpi_financial_summary=kpi_financial_summary,
            kpi_dashboards=kpi_dashboards,
            kpi_body_shop=kpi_body_shop,
            kpi_branch=kpi_branch,
            kpi_company=kpi_company,
            kpi_lease_rental=kpi_lease_rental,
            kpi_parts=kpi_parts,
            kpi_service=kpi_service,
            kpi_default_dashboard=kpi_default_dashboard,
            kpi_balance_sheet=kpi_balance_sheet,
            kpi_income_statement=kpi_income_statement,
            kpi_combined_sales=kpi_combined_sales,
            kpi_new_sales=kpi_new_sales,
            kpi_used_sales=kpi_used_sales,
            home_branch_only=home_branch_only,
        )

        return permission_detail

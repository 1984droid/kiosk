from enum import Enum


class ApplicationPermission(str, Enum):
    ADMIN = "Admin"
    ATPXREF = "ATPxRef"
    DISCLAIMER = "Disclaimer"
    HOMEBRANCHONLY = "HomeBranchOnly"
    KPIADMIN = "KpiAdmin"
    KPIBALANCESHEET = "KpiBalanceSheet"
    KPIBODYSHOP = "KpiBodyShop"
    KPIBRANCH = "KpiBranch"
    KPICOMBINEDSALES = "KpiCombinedSales"
    KPICORPORATE = "KpiCorporate"
    KPIDASHBOARDS = "KpiDashboards"
    KPIDEFAULTDASHBOARD = "KpiDefaultDashboard"
    KPIFINANCIALSUMMARY = "KpiFinancialSummary"
    KPIINCOMESTATEMENT = "KpiIncomeStatement"
    KPILEASERENTAL = "KpiLeaseRental"
    KPINEWSALES = "KpiNewSales"
    KPIPARTS = "KpiParts"
    KPISERVICE = "KpiService"
    KPIUSEDSALES = "KpiUsedSales"
    MAPPING = "Mapping"

    def __str__(self) -> str:
        return str(self.value)

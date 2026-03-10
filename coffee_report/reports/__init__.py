from coffee_report.reports.base import ReportBase
from coffee_report.reports.median_coffee import MedianCoffeeReport

REPORTS = {
    "median-coffee": MedianCoffeeReport,
}


def get_report(report_name: str) -> type[ReportBase]:
    if report_name not in REPORTS:
        available = ", ".join(REPORTS.keys())
        raise ValueError(f"Unknown report: '{report_name}'. Available reports: {available}")
    return REPORTS[report_name]


__all__ = ["ReportBase", "MedianCoffeeReport", "get_report"]

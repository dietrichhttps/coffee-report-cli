import pytest
from coffee_report.reports import get_report, REPORTS
from coffee_report.reports.median_coffee import MedianCoffeeReport


class TestGetReport:
    def test_get_existing_report(self):
        report_class = get_report("median-coffee")
        assert report_class == MedianCoffeeReport

    def test_get_unknown_report_raises_error(self):
        with pytest.raises(ValueError) as exc_info:
            get_report("unknown-report")
        assert "Unknown report" in str(exc_info.value)
        assert "unknown-report" in str(exc_info.value)

    def test_reports_dict_contains_median_coffee(self):
        assert "median-coffee" in REPORTS

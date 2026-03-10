import pytest
from coffee_report.reports.median_coffee import MedianCoffeeReport


class TestMedianCoffeeReport:
    def test_generate_returns_list(self):
        data = [
            {"student": "John", "coffee_spent": "100"},
            {"student": "Jane", "coffee_spent": "200"},
        ]
        report = MedianCoffeeReport()
        result = report.generate(data)
        assert isinstance(result, list)

    def test_calculate_median_single_student(self):
        data = [
            {"student": "John", "coffee_spent": "100"},
            {"student": "John", "coffee_spent": "200"},
            {"student": "John", "coffee_spent": "300"},
        ]
        report = MedianCoffeeReport()
        result = report.generate(data)
        assert len(result) == 1
        assert result[0]["student"] == "John"
        assert result[0]["median_coffee"] == 200

    def test_calculate_median_multiple_students(self):
        data = [
            {"student": "John", "coffee_spent": "100"},
            {"student": "John", "coffee_spent": "200"},
            {"student": "John", "coffee_spent": "300"},
            {"student": "Jane", "coffee_spent": "50"},
            {"student": "Jane", "coffee_spent": "150"},
            {"student": "Jane", "coffee_spent": "250"},
        ]
        report = MedianCoffeeReport()
        result = report.generate(data)
        assert len(result) == 2
        assert result[0]["student"] == "John"
        assert result[0]["median_coffee"] == 200
        assert result[1]["student"] == "Jane"
        assert result[1]["median_coffee"] == 150

    def test_sorted_by_median_descending(self):
        data = [
            {"student": "Low", "coffee_spent": "100"},
            {"student": "Low", "coffee_spent": "100"},
            {"student": "High", "coffee_spent": "500"},
            {"student": "High", "coffee_spent": "500"},
        ]
        report = MedianCoffeeReport()
        result = report.generate(data)
        assert result[0]["student"] == "High"
        assert result[1]["student"] == "Low"

    def test_median_with_even_count(self):
        data = [
            {"student": "John", "coffee_spent": "100"},
            {"student": "John", "coffee_spent": "200"},
            {"student": "John", "coffee_spent": "300"},
            {"student": "John", "coffee_spent": "400"},
        ]
        report = MedianCoffeeReport()
        result = report.generate(data)
        assert result[0]["median_coffee"] == 250

    def test_get_headers(self):
        report = MedianCoffeeReport()
        headers = report.get_headers()
        assert headers == ["student", "median_coffee"]

    def test_empty_data(self):
        report = MedianCoffeeReport()
        result = report.generate([])
        assert result == []

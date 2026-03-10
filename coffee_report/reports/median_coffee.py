from statistics import median
from typing import Any

from coffee_report.reports.base import ReportBase


class MedianCoffeeReport(ReportBase):
    def generate(self, data: list[dict[str, Any]]) -> list[dict[str, Any]]:
        student_spending: dict[str, list[int]] = {}
        
        for row in data:
            student = row["student"]
            coffee_spent = int(row["coffee_spent"])
            if student not in student_spending:
                student_spending[student] = []
            student_spending[student].append(coffee_spent)
        
        result = []
        for student, spending in student_spending.items():
            result.append({
                "student": student,
                "median_coffee": median(spending),
            })
        
        result.sort(key=lambda x: x["median_coffee"], reverse=True)
        return result

    def get_headers(self) -> list[str]:
        return ["student", "median_coffee"]

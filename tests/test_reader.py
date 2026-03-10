import pytest
from pathlib import Path
import tempfile
import csv

from coffee_report.reader import read_csv_files


class TestReadCsvFiles:
    def test_read_single_file(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["student", "coffee_spent"])
            writer.writeheader()
            writer.writerow({"student": "John", "coffee_spent": "100"})
            temp_path = f.name
        
        try:
            result = read_csv_files([temp_path])
            assert len(result) == 1
            assert result[0]["student"] == "John"
            assert result[0]["coffee_spent"] == "100"
        finally:
            Path(temp_path).unlink()

    def test_read_multiple_files(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f1:
            writer1 = csv.DictWriter(f1, fieldnames=["student", "coffee_spent"])
            writer1.writeheader()
            writer1.writerow({"student": "John", "coffee_spent": "100"})
            temp_path1 = f1.name
        
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f2:
            writer2 = csv.DictWriter(f2, fieldnames=["student", "coffee_spent"])
            writer2.writeheader()
            writer2.writerow({"student": "Jane", "coffee_spent": "200"})
            temp_path2 = f2.name
        
        try:
            result = read_csv_files([temp_path1, temp_path2])
            assert len(result) == 2
        finally:
            Path(temp_path1).unlink()
            Path(temp_path2).unlink()

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_csv_files(["nonexistent.csv"])

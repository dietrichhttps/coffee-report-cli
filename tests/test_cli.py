import pytest
import sys
from pathlib import Path
import tempfile
import csv
from unittest.mock import patch

from main import main


class TestCLI:
    def test_cli_with_valid_files(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["student", "date", "coffee_spent", "sleep_hours", "study_hours", "mood", "exam"])
            writer.writeheader()
            writer.writerow({
                "student": "John",
                "date": "2024-06-01",
                "coffee_spent": "100",
                "sleep_hours": "7.0",
                "study_hours": "5",
                "mood": "good",
                "exam": "Math"
            })
            temp_path = f.name
        
        try:
            with patch.object(sys, "argv", ["main.py", "--files", temp_path, "--report", "median-coffee"]):
                main()
        finally:
            Path(temp_path).unlink()

    def test_cli_with_nonexistent_file(self):
        with patch.object(sys, "argv", ["main.py", "--files", "nonexistent.csv", "--report", "median-coffee"]):
            with pytest.raises(SystemExit) as exc_info:
                main()
            assert exc_info.value.code == 1

    def test_cli_with_unknown_report(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False, encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["student", "date", "coffee_spent", "sleep_hours", "study_hours", "mood", "exam"])
            writer.writeheader()
            temp_path = f.name
        
        try:
            with patch.object(sys, "argv", ["main.py", "--files", temp_path, "--report", "unknown"]):
                with pytest.raises(SystemExit) as exc_info:
                    main()
                assert exc_info.value.code == 1
        finally:
            Path(temp_path).unlink()

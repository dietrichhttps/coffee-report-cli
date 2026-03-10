import csv
from pathlib import Path
from typing import Any


def read_csv_files(file_paths: list[str]) -> list[dict[str, Any]]:
    all_data = []
    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                all_data.append(row)
    return all_data

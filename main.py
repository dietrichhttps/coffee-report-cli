import argparse
import sys
from tabulate import tabulate

from coffee_report.reader import read_csv_files
from coffee_report.reports import get_report


def main():
    parser = argparse.ArgumentParser(
        description="Generate reports from student exam preparation data"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Paths to CSV files with student data",
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Report type (e.g., median-coffee)",
    )
    
    args = parser.parse_args()
    
    try:
        data = read_csv_files(args.files)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    try:
        report_class = get_report(args.report)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    report = report_class()
    result = report.generate(data)
    headers = report.get_headers()
    
    print(tabulate(result, headers="keys", tablefmt="grid"))


if __name__ == "__main__":
    main()

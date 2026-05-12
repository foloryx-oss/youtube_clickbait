import argparse
import sys

from formatter import print_table
from reader import read_csv_files
from reports.clickbait import ClickbaitReport


REPORTS = {
    "clickbait": ClickbaitReport,
}


def parse_args():
    parser = argparse.ArgumentParser(
        description="YouTube CSV reports"
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="CSV files paths",
    )

    parser.add_argument(
        "--report",
        required=True,
        choices=REPORTS.keys(),
        help="Report name",
    )

    return parser.parse_args()


def main():
    args = parse_args()

    rows = read_csv_files(args.files)

    report_class = REPORTS.get(args.report)

    if report_class is None:
        print(f"Unknown report: {args.report}")
        sys.exit(1)

    report = report_class(rows)

    result = report.build()

    print_table(result)


if __name__ == "__main__":
    main()
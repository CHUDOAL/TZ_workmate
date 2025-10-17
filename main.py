import argparse
from report.avg_rating import Avg_Rating_Report
from tabulate import tabulate

def main():
    parser = argparse.ArgumentParser(description='Generate reports from CSV files.')
    parser.add_argument('--files', nargs='+', required=True, help='List of CSV files')
    parser.add_argument('--report', required=True, help='Type of report to generate')
    args = parser.parse_args()

    if args.report == 'average-rating':
        report = Avg_Rating_Report()
        data = report.generate(args.files)
        print(tabulate(data, headers='keys', tablefmt='grid'))
    else:
        raise ValueError(f"Unknown report type: {args.report}")

if __name__ == '__main__':
    main()

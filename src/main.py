import argparse
from tabulate import tabulate # type: ignore
from utils import read_csv
from reports.average_rating import AverageRatingReport

REPORTS = {
    "average-rating": AverageRatingReport,
}

def main():
    parser = argparse.ArgumentParser(description="Генератор отчетов по CSV файлам.")
    parser.add_argument("--files", nargs='+', required=True, help="Пути к CSV файлам.")
    parser.add_argument("--report", required=True, help="Тип отчета для генерации.")
    args = parser.parse_args()

    if args.report not in REPORTS:
        print(f"Неизвестный отчёт: {args.report}")
        print(f"Доступные отчёты: {', '.join(REPORTS.keys())}")
        return

    data = read_csv(args.files)
    report_class = REPORTS[args.report]
    report = report_class()
    result = report.generate(data)

    print(tabulate(result, headers="keys", tablefmt="grid", showindex=True))
    
if __name__ == "__main__":
    main()
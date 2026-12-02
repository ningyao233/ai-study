from pathlib import Path

from day07_evaluator import build_report
from day07_io_utils import load_plans_from_csv, save_report_to_json

BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "orders.csv"
REPORT_PATH = BASE_DIR / "report.json"


def main() -> None:
    valid_plans, skipped = load_plans_from_csv(CSV_PATH)
    report = build_report(valid_plans, skipped)
    save_report_to_json(report, REPORT_PATH)
    print(f"\n✅ 模块化流水线完成！报告已生成：{REPORT_PATH}")


if __name__ == "__main__":
    main()
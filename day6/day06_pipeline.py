import csv
import json
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "orders.csv"
REPORT_PATH = BASE_DIR / "report.json"


@dataclass
class DeliveryPlan:
    name: str
    distance: float
    weight: float
    is_feasible: bool

    def calc_cost(self) -> float:
        return self.distance * 3.5 + self.weight * 2.0


def parse_row(row: dict[str, str]) -> DeliveryPlan:
    name = row["name"].strip()
    distance = float(row["distance"])
    weight = float(row["weight"])
    is_feasible = row["is_feasible"].strip().lower() == "true"

    if distance < 0 or weight < 0:
        raise ValueError(f"距离或重量不能为负：distance={distance}, weight={weight}")

    return DeliveryPlan(name=name, distance=distance, weight=weight, is_feasible=is_feasible)


def run_pipeline() -> None:
    valid_plans: list[DeliveryPlan] = []
    skipped = 0

    with open(CSV_PATH, "r", encoding="utf-8") as f:
        for idx, row in enumerate(csv.DictReader(f), start=1):
            try:
                valid_plans.append(parse_row(row))
            except (KeyError, ValueError) as e:
                skipped += 1
                print(f"⚠️ 第 {idx} 行跳过：{e}")

    feasible = [p for p in valid_plans if p.is_feasible]
    best = min(feasible, key=lambda p: p.calc_cost()) if feasible else None

    report = {
        "valid_count": len(valid_plans),
        "skipped_count": skipped,
        "feasible_count": len(feasible),
        "best_plan": best.name if best else None,
        "best_cost": round(best.calc_cost(), 2) if best else None,
    }

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 流水线完成！报告已生成：{REPORT_PATH}")


if __name__ == "__main__":
    run_pipeline()
import csv
import json
from pathlib import Path

from day07_models import DeliveryPlan


def parse_row(row: dict[str, str]) -> DeliveryPlan:
    name = row["name"].strip()
    distance = float(row["distance"])
    weight = float(row["weight"])
    is_feasible = row["is_feasible"].strip().lower() == "true"

    if distance < 0 or weight < 0:
        raise ValueError(f"距离或重量不能为负：distance={distance}, weight={weight}")

    return DeliveryPlan(name=name, distance=distance, weight=weight, is_feasible=is_feasible)


def load_plans_from_csv(csv_path: Path) -> tuple[list[DeliveryPlan], int]:
    """从 CSV 读取并清洗方案，返回 (合法方案列表, 跳过行数)"""
    valid_plans: list[DeliveryPlan] = []
    skipped = 0

    with open(csv_path, "r", encoding="utf-8") as f:
        for idx, row in enumerate(csv.DictReader(f), start=1):
            try:
                valid_plans.append(parse_row(row))
            except (KeyError, ValueError) as e:
                skipped += 1
                print(f"⚠️ 第 {idx} 行跳过：{e}")

    return valid_plans, skipped


def save_report_to_json(report: dict, json_path: Path) -> None:
    """把报告字典保存为 JSON 文件"""
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
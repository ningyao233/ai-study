import csv
from pathlib import Path

BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "orders.csv"

# 1. 写入模拟订单表格（故意混入 2 条脏数据）
fieldnames = ["name", "distance", "weight", "is_feasible"]
rows = [
    {"name": "方案A", "distance": "12.0", "weight": "8.0", "is_feasible": "true"},
    {"name": "方案B", "distance": "10.0", "weight": "5.0", "is_feasible": "true"},
    {"name": "方案C", "distance": "6.0", "weight": "4.0", "is_feasible": "false"},
    {"name": "脏数据1", "distance": "未知", "weight": "5.0", "is_feasible": "true"},
    {"name": "脏数据2", "distance": "-3.0", "weight": "4.0", "is_feasible": "true"},
]

with open(CSV_PATH, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()      # 先写表头：name,distance,weight,is_feasible
    writer.writerows(rows)    # 一次性写入所有行

print(f"✅ 已生成表格：{CSV_PATH}\n")

# 2. 按字典逐行读取 CSV
with open(CSV_PATH, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for idx, row in enumerate(reader, start=1):
        print(f"第 {idx} 行：{row}  (distance 类型={type(row['distance']).__name__})")
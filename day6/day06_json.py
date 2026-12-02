import json
from pathlib import Path

# 1. 定位到当前脚本所在的 day6 文件夹
BASE_DIR = Path(__file__).parent
JSON_PATH = BASE_DIR / "plans.json"

# 2. 准备要保存的数据（列表里装字典）
plans = [
    {"name": "方案A", "distance": 12.0, "weight": 8.0, "is_feasible": True},
    {"name": "方案B", "distance": 10.0, "weight": 5.0, "is_feasible": True},
    {"name": "方案C", "distance": 6.0, "weight": 4.0, "is_feasible": False},
]

# 3. 写入 JSON 文件（"w" = write 覆盖写入）
with open(JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(plans, f, ensure_ascii=False, indent=2)

print(f"✅ 已写入文件：{JSON_PATH}")

# 4. 从 JSON 文件读回 Python（"r" = read 只读）
with open(JSON_PATH, "r", encoding="utf-8") as f:
    loaded_plans = json.load(f)

print(f"📖 读取成功，共 {len(loaded_plans)} 条方案，类型是 {type(loaded_plans).__name__}")
for p in loaded_plans:
    print("  -", p["name"], "可行吗？", p["is_feasible"])
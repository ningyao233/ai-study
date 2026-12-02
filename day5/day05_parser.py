from dataclasses import dataclass


@dataclass
class DeliveryPlan:
    name: str
    distance: float
    weight: float


def parse_plan(raw: dict) -> DeliveryPlan:
    """把一条原始字典解析成合法的 DeliveryPlan，不合法就抛出异常"""
    name = str(raw["name"])
    distance = float(raw["distance"])
    weight = float(raw["weight"])

    if distance < 0 or weight < 0:
        raise ValueError(f"距离或重量不能为负：distance={distance}, weight={weight}")

    return DeliveryPlan(name=name, distance=distance, weight=weight)


if __name__ == "__main__":
    raw_records = [
        {"name": "方案A", "distance": "12.5", "weight": "8"},   # 字符串数字，可正常转 float
        {"name": "方案B", "distance": "未知", "weight": "5"},   # ValueError
        {"distance": 10.0, "weight": 4.0},                      # KeyError（缺 name）
        {"name": "方案D", "distance": -2.0, "weight": 6.0},     # ValueError（负数）
        {"name": "方案E", "distance": None, "weight": 3.0},     # TypeError
    ]

    valid_plans: list[DeliveryPlan] = []

    for idx, record in enumerate(raw_records, start=1):
        try:
            plan = parse_plan(record)
            valid_plans.append(plan)
            print(f"✅ 第 {idx} 条解析成功：{plan}")
        # 👉 小挑战：用元组同时捕获 KeyError、ValueError、TypeError 三种异常
        except (KeyError, ValueError, TypeError) as e:
            print(f"⚠️ 第 {idx} 条跳过（{type(e).__name__}）：{e}")

    print(f"\n共解析出 {len(valid_plans)} 条合法方案。")
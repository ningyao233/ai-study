def calc_plan_cost(plan:dict) -> float:
    distances: list[float] = plan["distances"]
    rate: float = plan.get('rate',2.5)
    base_fee: float = plan.get('base_fee',10.0)
    return base_fee + rate *sum(distances)


def evaluate_plans(plans:list[dict],budget:float) -> float:
    scored = [{"name": p["name"],"cost": calc_plan_cost(p)}
              for p in plans
              ]
    fleasible = [item for item in scored if item["cost"] <= budget]

    ranked = sorted(fleasible, key=lambda item: item["cost"])

    best = ranked[0] if ranked else None

    return {
        "budget": budget,
        "feasible_count": len(ranked),
        "best_plan":best,
        "ranking": ranked,
    }



if __name__ == "__main__":
    plans = [
        {"name": "方案A", "distances": [10.0, 15.0], "rate": 3.0},
        {"name": "方案B", "distances": [8.0, 12.0, 5.0]},  # 故意没写 rate，用默认值
        {"name": "方案C", "distances": [20.0, 18.0], "rate": 2.0, "base_fee": 15.0},
    ]
    for p in plans:
        cost = calc_plan_cost(p)
        print(f"{p['name']} 总成本：{cost:.2f}元")

    report = evaluate_plans(plans, budget=90.0)
    print("\n=== 配送决策报告 ===")
    print(f"预算上限：{report['budget']} 元 | 可行方案数：{report['feasible_count']}")
    print(f"推荐最优方案：{report['best_plan']}")
    print(f"可行方案排名：{report['ranking']}")
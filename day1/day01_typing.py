def calc_route_cost(distance:list[float],unit_cost:float)->float:
    total_diatance = sum(distance)
    return total_diatance*unit_cost




def filter_feasible_plans(costs:dict[str,float],budget:float)->list[str]:
    feasible = []
    for plan_name,cost in costs.items():
        if cost <= budget:
            feasible.append(plan_name)
    return feasible


def summarize_scores(scores:list[int])->list[str,float]:
    return {
        "min":min(scores),
        "max":max(scores),
        "avg":sum(scores)/len(scores)
    }



if __name__ == "__main__":
    my_distance = [12.5, 8.0, 15.5]
    result = calc_route_cost(my_distance, 3.0)
    print(f"运输总成本：{result} 元")

    plans = {"方案A": 120.0, "方案B": 95.5, "方案C": 80.0}
    ok_plans=filter_feasible_plans(plans, 100.0)
    print(f"预算内的可行方案：{ok_plans}")

    my_scores = [78, 92, 85, 95, 80]
    summary = summarize_scores(my_scores)
    print(f"分数统计：{summary}")



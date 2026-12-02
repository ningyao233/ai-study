def calc_delivery_fee(distance:float,rate:float = 2.5,base_fee:float = 10.0)->float:
    return base_fee + distance * rate



def find_cheapest_plan(costs:dict[str,float]) -> str| None:
    if not costs:
        return None

    best_name = ""
    best_cost = float("inf")
    for name,cost in costs.items():
        if cost < best_cost:
            best_name = name
            best_cost = cost
    return best_name



def filter_feasible_plans_fast(costs:dict[str,float],budget:float)->list[str]:
    return [name for name,cost in costs.items() if cost <= budget]


def scale_distances(distances: list[float], factor: float = 2.0) -> list[float]:
    """把每段距离都乘以系数 factor（把 ___ 填上试试）"""
    return [d*factor for d in distances]


def contains_duplicate(nums:list[int]) -> bool:
    seen: set[int] = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False



def contains_duplicate_fast(nums: list[int]) ->bool:
    return len(set(nums)) < len(nums)



if __name__ == '__main__':
    print(f"默认计费：{calc_delivery_fee(10.0)}元")
    print(f"加急计费：{calc_delivery_fee(10.0,rate=3.0)}元")


    plans = {"方案A": 120.0, "方案B": 85.5, "方案C": 99.0}
    print(f"最便宜方案：{find_cheapest_plan(plans)}")
    print(f"空字典测试：{find_cheapest_plan({})}")


    print(f"快速筛选：{filter_feasible_plans_fast(plans, 100.0)}")
    print(f"距离翻倍：{scale_distances([1.5, 3.0, 4.5])}")

    print(contains_duplicate([1, 2, 3, 1]))
    print(contains_duplicate_fast([1, 2, 3, 4]))
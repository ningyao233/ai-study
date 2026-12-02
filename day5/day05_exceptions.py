def calc_route_cost(distance: float, weight: float) -> float:
    if distance < 0:
        raise ValueError(f"距离不能为负数，收到：{distance}")
    if weight < 0:
        raise ValueError(f"重量不能为负数，收到：{weight}")
    return distance * 3.5 + weight * 2.0


if __name__ == "__main__":
    orders = [
        ("订单1", 10.0, 5.0),
        ("订单2", -3.0, 5.0),   # 脏数据：负距离
        ("订单3", 8.0, 4.0),
        ("订单4", 6.0, -2.0),   # 脏数据：负重量
    ]

    valid_costs: list[float] = []

    for name, dist, wt in orders:
        try:
            cost = calc_route_cost(dist, wt)
            valid_costs.append(cost)
            print(f"✅ {name} 计算成功：{cost:.2f} 元")
        except ValueError as e:
            print(f"⚠️ {name} 已跳过，原因：{e}")

    print(f"\n全部处理完成！有效订单数：{len(valid_costs)}，总成本：{sum(valid_costs):.2f} 元")
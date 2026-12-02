def max_profit(prices: list[int]) -> int:
    min_price = float("inf")
    max_gain = 0

    for price in prices:
        min_price = min(min_price,price)
        profit = price - min_price
        max_gain = max(max_gain,profit)


    return int(max_gain)


if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))  # 期望 5
    print(max_profit([7, 6, 4, 3, 1]))     # 期望 0
    print(max_profit([2, 4, 1]))           # 期望 2
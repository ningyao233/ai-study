def move_zeroes(nums: list[int]) -> None:
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1


if __name__ == "__main__":
    case1 = [0, 1, 0, 3, 12]
    move_zeroes(case1)
    print(case1)  # 期望 [1, 3, 12, 0, 0]

    case2 = [0]
    move_zeroes(case2)
    print(case2)  # 期望 [0]

    case3 = [1, 0, 2, 0, 0, 5]
    move_zeroes(case3)
    print(case3)  # 期望 [1, 2, 5, 0, 0, 0]
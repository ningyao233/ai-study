def search(nums: list[int], target: int) -> int:
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
            ...
        else:
            # 👉 填空 2：中点太大，把右边界收缩到 mid 的左边一格
            right = mid - 1

    return -1


if __name__ == "__main__":
    print(search([-1, 0, 3, 5, 9, 12], 9))   # 期望 4
    print(search([-1, 0, 3, 5, 9, 12], 2))   # 期望 -1
    print(search([5], 5))                    # 期望 0
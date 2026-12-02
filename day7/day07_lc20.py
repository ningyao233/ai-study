def is_valid(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []

    for ch in s:
        if ch in pairs:
            # 👉 填空 1：遇到右括号，如果栈为空 或 弹出的栈顶不等于 pairs[ch]，返回 False
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            # 遇到左括号，压入栈顶
            stack.append(ch)

    # 👉 填空 2：全部扫完后，只有栈为空才算合法（返回 bool）
    return len(stack) == 0


if __name__ == "__main__":
    print(is_valid("()[]{}"))   # 期望 True
    print(is_valid("{[]}"))     # 期望 True
    print(is_valid("(]"))       # 期望 False
    print(is_valid("([)]"))     # 期望 False
    print(is_valid("("))        # 期望 False
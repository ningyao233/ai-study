def is_palindrome(s:str) -> bool:
    left = 0
    right = len(s) - 1
    while lef < right:
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue
        if s[left].lower() != s[right].lower():
            return False
        else:
            left += 1
            right -= 1
    return True

if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))  # 期望 True
    print(is_palindrome("race a car"))                      # 期望 False
    print(is_palindrome(" "))     
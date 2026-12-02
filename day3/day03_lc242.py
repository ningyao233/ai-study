def is_anagram(s:str,t:str) -> bool:
    if len(s) != len(t):
        return False
    counts: dict[str,int]={}
    for ch in s:
        counts[ch] = counts.get(ch,0)+1
    for ch in t:
        counts[ch] = counts.get(ch,0)-1
        if counts[ch] < 0:
            return False
    return True

if __name__ == "__main__":
    print(is_anagram("anagram", "nagaram"))  # 预期：True
    print(is_anagram("rat", "car"))
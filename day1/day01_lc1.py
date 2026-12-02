def two_sum(nums:list[int],target:int)->list[int]:
    seen:dict[int,int] = {}
    for i,num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need],i]
        seen[num] = i
    return []

if __name__=="__main__":
    print(two_sum([2, 7, 11, 15], 9))

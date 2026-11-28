# Input: 
nums = [2, 7, 11, 15]
target = 18
# Output: [0, 1]

def two_sum(nums: list[int], target: int) -> list[int]:
    # 1st approach
    # for i in range(len(nums)):
    #     for j in range(len(nums)):
    #         if nums[i] + nums[j] == target:
    #             return [i, j]
            
    # 2nd approach
    seen = {}
    for i in range(len(nums)):
        if target - nums[i] in seen:
            return [i, seen[target-nums[i]]]
        seen[nums[i]] = i
    
    return -1
            
print(two_sum(nums, target))
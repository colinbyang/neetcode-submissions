class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        new_nums = {}
        for i, v in enumerate(nums):
            new_nums[v] = i
        
        for i, v in enumerate(nums):
            difference = target - v
            if difference in new_nums and i != new_nums.get(difference):
                return [i, new_nums.get(difference)]

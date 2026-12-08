class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}
        for i in range(len(nums)):
            nums_dict[nums[i]] = i
        for i in range(len(nums)):
            current_target = target - nums[i]
            if current_target in nums and nums_dict.get(current_target) != i:
                return [i, nums_dict.get(current_target)]
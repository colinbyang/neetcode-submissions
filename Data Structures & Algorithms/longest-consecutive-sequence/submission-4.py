class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setted = set(nums)
        highest = 0
        for i in range(len(nums)):
            current = 1
            if (nums[i] - 1) not in setted:
                cur_num = nums[i]
                while (cur_num + 1) in setted:
                    current += 1
                    cur_num += 1
                highest = max(current,highest)
        
        return highest
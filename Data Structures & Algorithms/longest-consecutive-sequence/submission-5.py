class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setted = set(nums)
        highest = 0
        for num in setted:
            current = 1
            if (num - 1) not in setted:
                cur_num = num 
                while (cur_num + 1) in setted:
                    current += 1
                    cur_num += 1
                highest = max(current,highest)
        
        return highest
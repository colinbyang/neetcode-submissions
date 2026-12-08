class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        sol = 0
    
        for num in numset:
            if num - 1 not in numset:
                curr = 1
                while num + 1 in numset:
                    curr += 1
                    num += 1
                sol = max(sol, curr)
            
        return sol
            


        

        
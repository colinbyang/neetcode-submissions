class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        best = nums[r]
        while l <= r:
            m = (l + r) // 2
            best = min(best, nums[m])
            if nums[l] < nums[r]:
                    best = min(best,nums[l])
                    break

            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1
        
       
        return best
        
       
 
from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        n = len(nums)

        for i in range(n - 2):  # stop at n-2
            if i > 0 and nums[i] == nums[i - 1]:
                continue  # skip duplicate anchors

            current = nums[i]
            first = i + 1
            last = n - 1

            while first < last:
                s = current + nums[first] + nums[last]
                if s > 0:
                    last -= 1
                elif s < 0:
                    first += 1
                else:
                    # append values (order doesn’t matter for LeetCode)
                    result.append([nums[i], nums[first], nums[last]])
                    first += 1
                    last -= 1
                    # skip duplicates relative to the just-moved positions
                    while first < last and nums[first] == nums[first - 1]:
                        first += 1
                    while first < last and nums[last] == nums[last + 1]:
                        last -= 1

        return result


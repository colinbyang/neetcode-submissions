class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        total = [[] for i in range(len(nums) + 1)]
        counts = {}
         
        for i in range(len(nums)):
            counts[nums[i]] = counts.get(nums[i], 0) + 1
        
        for key, value in counts.items():
            total[value].append(key)
        
        result = []

        for i in range(len(total) - 1, 0, -1):
            for j in range(len(total[i])):
                result.append(total[i][j])
                if len(result) >= k:
                    return result
            
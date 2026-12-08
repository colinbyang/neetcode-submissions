class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        total = {}
        freq = [[] for i in range(len(nums) + 1)]
        for i in range(len(nums)):
            total[nums[i]] = 1 + total.get(nums[i],0)
        for n, c in total.items():
            freq[c].append(n)
        
        res = []

        for i in range(len(freq)-1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res


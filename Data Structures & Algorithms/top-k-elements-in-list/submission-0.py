class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = {}
        result = []
        for i, v in enumerate(nums):
            res[v] = 1 + res.get(v, 0)
        for j in range(k):
            maxi = max(res, key=res.get)
            result.append(maxi)
            res.pop(maxi)
        return result
            


        
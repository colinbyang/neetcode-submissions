class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n == 0:
            return 0

        maxLeft = [0] * n
        maxRight = [0] * n
        best = 0
        total = 0
        for i in range(len(height)):
            best = max(height[i], best)
            maxLeft[i] = best
        best = 0
        for i in range(len(height)-1,-1,-1):
            best = max(height[i], best)
            maxRight[i] = best
        for i in range(len(height)):
            total += (min(maxRight[i], maxLeft[i]) - height[i])
        
        return total
        
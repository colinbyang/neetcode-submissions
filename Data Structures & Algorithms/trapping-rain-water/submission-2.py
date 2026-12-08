class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = [0] * len(height)
        maxRight = [0] * len(height)
        sol = 0

        curr = 0
        for i in range(len(height)):
            curr = max(curr, height[i])
            maxLeft[i] = curr

        curr = 0
        for i in range(len(height) - 1, -1, -1):
            curr = max(curr, height[i])
            maxRight[i] = curr
        
        for i in range(len(height)):
            sol += (min(maxLeft[i], maxRight[i]) - height[i])
        
        return sol
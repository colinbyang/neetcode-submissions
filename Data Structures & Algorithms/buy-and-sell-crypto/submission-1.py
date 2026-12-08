class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l , r = 0, 1
        profit = 0
        while r < len(prices):
            if profit < prices[r] - prices[l]:
                profit = prices[r] - prices[l]
            if prices[l] > prices[r]:
                l += 1
            else:
                r += 1
        return profit

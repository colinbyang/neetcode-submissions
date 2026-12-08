class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        best = 0
        curr = {}
        for r in range(len(s)):
            curr[s[r]] = curr.get(s[r], 0) + 1
            while curr[s[r]] > 1:
                curr[s[l]] -= 1
                l += 1
            best = max(best, r - l + 1)
        return best
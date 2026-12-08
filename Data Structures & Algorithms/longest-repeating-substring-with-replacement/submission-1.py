class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        longest = 0
        occurances = {}
        for r in range(len(s)):
            occurances[s[r]] = 1 + occurances.get(s[r], 0)
            while (r-l+1) - max(occurances.values()) > k:
                occurances[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)
        
        return longest

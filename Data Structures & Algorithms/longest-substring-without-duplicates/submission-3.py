class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        curr = set()
        largest = 0

        for r in range(len(s)):
            while s[r] in curr:
                curr.remove(s[l])
                l += 1
            
            curr.add(s[r])
            largest = max(largest, r-l+1)
        
        return largest
            
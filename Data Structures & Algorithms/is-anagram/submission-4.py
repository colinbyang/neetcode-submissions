class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        contain_s, contain_t = {},{}
        for i in range(len(s)):
            contain_s[s[i]] = 1+contain_s.get(s[i], 0)
            contain_t[t[i]] = 1+contain_t.get(t[i], 0)
        if contain_s == contain_t:
            return True
        return False

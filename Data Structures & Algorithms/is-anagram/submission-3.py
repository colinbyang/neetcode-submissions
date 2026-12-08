class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_total, t_total = {},{}
        for i in range(len(s)):
            s_total[s[i]] = 1 + s_total.get(s[i], 0)
            t_total[t[i]] = 1 + t_total.get(t[i], 0)
        if s_total == t_total:
            return True
        return False    
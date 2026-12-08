class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t) or t == "":
            return ""
        l = 0
        s_map = {}
        t_map = {}
        best = float("inf")
        best_idx = []

        for i in range(len(t)):
            t_map[t[i]] = t_map.get(t[i], 0) + 1
        need = len(t_map)
        have = 0

        for r in range(len(s)):
            if s[r] in t_map:
                s_map[s[r]] = s_map.get(s[r], 0) + 1

                if s_map.get(s[r]) == t_map.get(s[r]):
                    have += 1
                
            while have == need:
                if (r - l + 1) < best:
                    best_idx = (l,r)
                    best = r - l + 1

                if s[l] in t_map:
                    s_map[s[l]] -= 1
                    if s_map[s[l]] < t_map[s[l]]:
                        have -= 1
                l += 1
        
        ans = ""
        if best == float("inf"):
            return ans
        for i in range(best_idx[0], best_idx[1] + 1):
            ans += s[i]
        return ans

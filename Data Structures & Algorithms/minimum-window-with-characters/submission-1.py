class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "" or len(t) > len(s): return ""
        new_s = {}
        new_t = {}
        best_idx = []
        best = float("inf")
        l = 0
        for idx, char in enumerate(t):
            new_t[char] = new_t.get(char,0) + 1
        need = len(new_t)
        have = 0
        for r in range(len(s)):
            if s[r] in new_t:
                new_s[s[r]] = new_s.get(s[r],0) + 1
                if new_s.get(s[r]) == new_t.get(s[r]):
                    have += 1
            while need == have:
                if (r - l + 1) < best:
                    best = r - l + 1
                    best_idx = [l,r]
                if s[l] in new_t:
                    new_s[s[l]] -= 1
                    if new_s[s[l]] < new_t[s[l]]:
                        have -= 1
                l += 1
        ans = ""
        if best == float("inf"):
            return ans
        for i in range(best_idx[0], best_idx[1]+1):
            ans += s[i]
        return ans

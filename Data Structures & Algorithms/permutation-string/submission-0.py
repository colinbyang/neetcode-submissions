class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_map = {}
        s2_map = {}

        l = 0
        #count the letters in s1
        for i in range(len(s1)):
            s1_map[s1[i]] = 1 + s1_map.get(s1[i], 0)
            s2_map[s2[i]] = 1 + s2_map.get(s2[i], 0)

        if s2_map == s1_map:
            return True

        for r in range(len(s1), len(s2)):
            s2_map[s2[r]] = 1 + s2_map.get(s2[r], 0)

            s2_map[s2[l]] -= 1
            if s2_map[s2[l]] == 0:
                s2_map.pop(s2[l])
            l += 1
            if s2_map == s1_map:
                return True

                
            
        
        return False

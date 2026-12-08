class Solution:

    def encode(self, strs: List[str]) -> str:
        full_string = []
        for i in range(len(strs)):
            current = len(strs[i])
            full_string.append(str(current))
            full_string.append("#")
            full_string.append(strs[i])
        return "".join(full_string)

    def decode(self, s: str) -> List[str]:
        i = 0
        
        ans = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1

            length = int(s[i:j])
            i = j + 1

            ans.append(s[i:i + length])
            i += length
            
        return ans
            
        
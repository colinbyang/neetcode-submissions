class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = list(s)
        b,e = 0, len(s) - 1
        while b < e:
            while b < e and not s[e].isalnum():
                e-= 1
            while e > b and not s[b].isalnum():
                b+= 1    
            if s[b].lower() != s[e].lower():
                return False
            b += 1
            e -= 1
        return True
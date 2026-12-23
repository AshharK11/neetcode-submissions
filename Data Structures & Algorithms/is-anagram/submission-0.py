class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t) :
            return False
        alphab = [0] * 26
        for i in range (len(s)):
            alphab[ord(s[i]) - ord('a')] += 1
            alphab[ord(t[i]) - ord('a')] -= 1
        
        for val in alphab:
            if val != 0:
                return False
        return True
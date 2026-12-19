class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) == 1:
            return s
        elif len(s) == 2 and s[0] == s[1]:
            return s

        self.result = (0, 0)

        for i in range(len(s)):
            p1, p2 = i, i

            self.findPalindrome(p1, p2, s)

            if p2 + 1 < len(s) and s[p1] == s[p2 + 1]:
                self.findPalindrome(p1, p2 + 1, s)

        return s[self.result[0]:self.result[1] + 1] 
    
    def findPalindrome(self, p1, p2, s):
        while p1 >= 0 and p2 < len(s):
            if s[p1] == s[p2]:
                self.result = self.result if p2 - p1 <= self.result[1] - self.result[0] else (p1, p2)
                p1 -= 1
                p2 += 1

            else:
                break
            

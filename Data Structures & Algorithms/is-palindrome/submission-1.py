class Solution:
    def alphaNum(self, c):
        return "a" <= c <= "z" or "A" <= c <= "Z" or "0" <= c <= "9" 
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        head, tail = 0, len(s) - 1
        while (head < tail):
            while (head < tail and not self.alphaNum(s[head])):
                head += 1
            while (head < tail and not self.alphaNum(s[tail])):
                tail -= 1
            
            if (s[head].lower() != s[tail].lower()):
                return False
            else:
                head += 1
                tail -= 1
        
        return True
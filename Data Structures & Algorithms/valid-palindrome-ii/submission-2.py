class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrome(l, r):
            while l < r:
                if s[l] == s[r]: 
                    l += 1
                    r -= 1
                else:
                    return False
            return True
        
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            
            else:
                if isPalindrome(l + 1, r):
                    l += 2
                    r -= 1
                elif isPalindrome(l, r - 1):
                    l += 1
                    r -= 2
                else:
                    return False

        return True
    
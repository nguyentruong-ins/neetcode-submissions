class Solution:
    def isPalindrome(self, s: str) -> bool:
        whitelist = set("qwertuyiopasdfkjghlzxcvbnmQWERTUYIOPASDFKJGHLZXCVBNM0123456789")
        l, r = 0, len(s) - 1

        while l < r:
            if s[l] not in whitelist:
                l += 1
            elif s[r] not in whitelist:
                r -= 1
            else:
                if s[l].lower() == s[r].lower():
                    l += 1
                    r -= 1
                    continue
                else:
                    return False


        return True

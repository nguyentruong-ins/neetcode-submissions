class Solution:
    def validPalindrome(self, s: str) -> bool:
        l,r = 0,len(s) - 1
        while l < r:
            if s[l] == s[r]: 
                l += 1
                r -=1
            else:
                skipL = s[l+1:r+1]
                skipR = s[l:r]
                # print(f"skipL and right half:{skipL}, {s[:r+1]}")
                # print(f"skipR and left half:{skipR}, {s[l:]}")
                # print("----")
                if skipL == skipL[::-1] or skipR == skipR[::-1]: 
                    return True
                else:
                    return False
        return True

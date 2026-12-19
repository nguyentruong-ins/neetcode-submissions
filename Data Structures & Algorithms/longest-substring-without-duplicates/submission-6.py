class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if (len(s) == 0):
            return 0
        elif (len(s) == 1):
            return 1

        exist = {}
        l,r = 0,0
        exist[s[l]] = l
        exist[s[r]] = r

        res = 0
        while r < len(s):
            # Find max from [l -> r]
            res = max(res, len(s[l:r + 1]))
            print(s[l:r + 1])

            if r == len(s) - 1:
                break

            # Increase the right pointer one element 
            r += 1

            # If an instance of s[r] (r is updated)
            # Update the left pointer.
            if s[r] in exist:
                l = exist[s[r]] + 1 if exist[s[r]] >= l else l
            
            exist[s[r]] = r
        
        return res

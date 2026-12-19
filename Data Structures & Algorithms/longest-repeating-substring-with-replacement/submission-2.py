class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Initialize a hashmap for storing the character's existences
        count = {}
        res = 0

        # The left pointer
        l = 0

        # Slide the right pointer
        for r in range(len(s)):
            
            # Increase the freq of the character on the right pointer
            count[s[r]] = 1 + count.get(s[r], 0)

            # We will need to shrink the window if the number of characters we need 
            # to replace is bigger than the "k"
            while ((r - l + 1) - max(count.values()) > k):
                count[s[l]] -= 1
                l += 1
            
            # The result will be the maximum length of substring
            # because we can replace all the wrong character in the string.
            res = max(res, r - l + 1)
        
        return res

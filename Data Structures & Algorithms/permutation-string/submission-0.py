class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_freq = {}
        for c in s1:
            s1_freq[c] = 1 + s1_freq.get(c, 0)
        
        # If the length of the s2 string is less then the s1, return False
        if len(s2) < len(s1):
            return False

        s2_freq = {}
        l = 0
        for r in range(len(s2)):
            if (r - l + 1 > len(s1)):
                if (s2[l] in s2_freq):
                    s2_freq[s2[l]] = max(0, s2_freq[s2[l]] - 1)
                
                l += 1
            
            # Only update the s2_freq if the character exists in the s1_freq
            if (s2[r] in s1_freq):
                s2_freq[s2[r]] = 1 + s2_freq.get(s2[r], 0)

                # Check if the 2 freqs are the same
                valid = True
                for key in s1_freq.keys():
                    if (s1_freq[key] != s2_freq.get(key, 0)):
                        valid = False
                        break
                
                if (valid):
                    return True

        
        return False
        

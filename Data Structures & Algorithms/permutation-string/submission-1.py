class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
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
        """
        if (len(s1) > len(s2)): return False

        s1Count, s2Count = [0] * 26, [0] * 26
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1
            s2Count[ord(s2[i]) - ord('a')] += 1

        matches = 0
        for i in range(26):
            matches += (1 if s1Count[i] == s2Count[i] else 0)

        l = 0
        for r in range(len(s1), len(s2)):
            if (matches == 26): return True

            index = ord(s2[r]) - ord('a')
            s2Count[index] += 1
            if (s2Count[index] == s1Count[index]):
                matches += 1
            elif (s1Count[index] + 1 == s2Count[index]):
                matches -= 1

            index = ord(s2[l]) - ord('a')
            s2Count[index] -= 1
            if (s2Count[index] == s1Count[index]):
                matches += 1
            elif (s1Count[index] - 1 == s2Count[index]):
                matches -= 1
            l += 1
        
        return matches == 26
            


class Solution:
    def countSubstringsNt(self, s: str) -> int:
        count = 0

        for i in range(len(s)):
            l, r = i, i
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    count += 1
                    l -= 1
                    r += 1
                    continue
                
                break

            if i < len(s) - 1 and s[i] == s[i + 1]:
                l, r = i, i + 1
                while l >= 0 and r < len(s):
                    if s[l] == s[r]:
                        count += 1
                        l -= 1
                        r += 1
                        continue
                    
                    break
            
        return count
                
    def countSubstrings(self, s: str) -> int:
        memory = [[False] * len(s) for i in range(len(s))]
        count = 0

        for i in range(len(s)):
            for j in range(0, i + 1):
                if s[i] == s[j] and (i - j <= 2 or memory[j + 1][i - 1]):
                    memory[j][i] = True
                    count += 1
        
        return count


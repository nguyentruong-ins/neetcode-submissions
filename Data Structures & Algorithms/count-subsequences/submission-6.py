class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = {}
        def dfs(i, j):
            if j == len(t): return 1
            if i == len(s): return 0
            if (i, j) in dp: return dp[(i, j)]

            result = dfs(i + 1, j)
            if s[i] == t[j]:
                result += dfs(i + 1, j+ 1)
            
            dp[(i, j)] = result
            return result
        
        return dfs(0, 0)
            
            
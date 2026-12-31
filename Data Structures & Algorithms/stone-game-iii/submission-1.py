class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        n = len(stoneValue)
        dp = [[None] * 2 for _ in stoneValue]

        def dfs(i, alice):
            if i == n: return 0
            if dp[i][alice] is not None: return dp[i][alice]

            res = float("-inf") if alice else float("inf")
            count = 0
            for j in range(i, min(i + 3, n)):
                if alice:
                    count += stoneValue[j]
                    res = max(res, count + dfs(j + 1, 0))
                else:
                    count -= stoneValue[j]
                    res = min(res, count + dfs(j + 1, 1))
            
            dp[i][alice] = res
            return res
        
        res = dfs(0, 1)
        if res == 0: return "Tie"
        return "Alice" if res > 0 else "Bob"
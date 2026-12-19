class Solution:
    def numDecodings(self, s: str) -> int:
        self.result = 0
        dp = {}

        def dfs(i):
            if i >= len(s):
                return 1
            if s[i] == "0":
                return 0
            if i in dp:
                return dp[i]

            first_val = dfs(i + 1)
            second_val = 0

            two_digits = int(s[i : i + 2]) 
            if two_digits >= 10 and two_digits <= 26:
                second_val = dfs(i + 2)
            
            
            dp[i] = first_val + second_val

            return first_val + second_val

        return dfs(0)
            


            


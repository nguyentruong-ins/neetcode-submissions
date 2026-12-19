class Solution:
    def climbStairsDfs(self, n: int) -> int:
        self.result = 0

        def dfs(n: int) -> int:
            if n == 0:
                self.result += 1
                return
            elif n < 0:
                return

            dfs(n - 1)
            dfs(n - 2)
        
        dfs(n)
        return self.result
    
    def climbStairs(self, n: int) -> int:
        one, two = 1, 1

        for i in range(n - 1):
            two, one = one, one + two
            
        return one
            

        
class Solution:
    # No efficient
    def coinChangeNt(self, coins: List[int], amount: int) -> int:
        self.memory = {}

        def dfs(current: int):
            if current == 0:
                return 0
            
            current_result = -1
            for coin in coins:
                if current - coin > 0 and current - coin in self.memory:
                    new_no_coins = 1 + self.memory[current- coin]
                else:
                    if current - coin >= 0: 
                        dfs_result = dfs(current - coin)
                        if dfs_result != -1:
                            new_no_coins = 1 + dfs(current - coin)
                        else:
                            new_no_coins = -1
                    else:
                        new_no_coins = -1
                
                if new_no_coins != -1:
                    current_result = new_no_coins if current_result == -1 else min(current_result, new_no_coins)
            
            if current_result != -1:
                self.memory[amount] = current_result

            return current_result
        
        result = dfs(amount)
        return result

    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs(current):
            if current in memo:
                return memo[current]
            if current == 0:
                return 0

            res = 1e9
            for coin in coins:
                if current - coin >= 0:
                    res = min(res, 1 + dfs(current - coin))
            
            memo[current] = res
            return res
        
        result = dfs(amount)
        return -1 if result >= 1e9 else result

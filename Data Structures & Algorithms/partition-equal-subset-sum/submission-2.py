class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 == 1:
            return False

        half = sum(nums) // 2
        memo = [[-1] * (len(nums) + 1) for _ in range(half + 1)]
        def dfs(curSum: int, i: int) -> bool:
            if curSum == half:
                return True
            elif curSum > half:
                return False
            elif i >= len(nums):
                return False
            if memo[curSum][i] != -1:
                return memo[curSum][i]
            
            memo[curSum][i] = dfs(curSum + nums[i], i + 1) or dfs(curSum, i + 1)
            return memo[curSum][i]
        
        return dfs(0, 0)

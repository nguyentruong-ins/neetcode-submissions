class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 == 1:
            return False

        half = sum(nums) // 2

        def dfs(curSum: int, i: int) -> bool:
            if curSum == half:
                return True
            elif i >= len(nums):
                return False
            
            if dfs(curSum + nums[i], i + 1) or dfs(curSum, i + 1):
                return True
            
            return False
        
        return dfs(0, 0)

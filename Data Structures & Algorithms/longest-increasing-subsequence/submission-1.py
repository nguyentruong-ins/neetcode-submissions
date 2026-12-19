class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        nums = [-999999] + nums
        memo = {len(nums): 0}
        def dfs(i: int) -> int:
            if i == len(nums):
                return 0
            
            if i in memo:
                return memo[i]

            currMax = 0
            for j in range(i, len(nums)):
                if nums[j] > nums[i]:
                    currMax = max(currMax, dfs(j))
            
            memo[i] = currMax + 1
            return currMax + 1

        return dfs(0) - 1
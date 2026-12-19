class Solution:
    def lengthOfLISNT(self, nums: List[int]) -> int:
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

    def lengthOfLIS(self, nums: List[int]) -> int:
        LIS = [1] * len(nums)

        for i in range(len(nums) - 1, -1, -1):
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    # We need to compare between the current LIS[i]
                    # because there is a chance in the previous turn the LIS[i] already is updated 
                    # -> So we want to get the max value
                    LIS[i] = max(LIS[i], 1 + LIS[j])

        return max(LIS)
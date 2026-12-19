class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curSum = nums[0]
        res = curSum

        for i in range(1, len(nums)):
            curSum += nums[i]
            if curSum < nums[i]:
                curSum = nums[i]
            
            res = max(res, curSum)
    
        return res
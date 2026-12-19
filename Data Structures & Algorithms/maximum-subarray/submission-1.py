class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = nums[0]
        result = current_sum
        l, r = 0, 0

        while l <= r < len(nums) - 1:
            r += 1
            current_sum += nums[r]

            if current_sum < nums[r]:
                l = r
                current_sum = nums[r]

            result = max(result, current_sum)
        
        return result
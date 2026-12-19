class Solution:
    def rob(self, nums: List[int]) -> int:
        # Handle for edge cases
        if len(nums) == 1:
            return nums[0]
        
        elif len(nums) == 2:
            return max(nums[0], nums[1])
        
        elif len(nums) >= 3:
            one, two, three = nums[-3] + nums[-1], nums[-2], nums[-1]

            for i in range(4, len(nums) + 1):
                curr = nums[-i] + max(two, three)
                one, two, three = curr, one, two
            
            return max(one, two)

        else:
            return 0

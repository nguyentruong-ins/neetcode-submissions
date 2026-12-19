class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]


        # first round
        one, two = 0, 0
        for i in range(len(nums) - 1):
            one, two = two, max(one + nums[i], two)
        
        first_max = two

        # Second round
        one, two = 0, 0
        for i in range(1, len(nums)):
            one, two = two, max(one + nums[i], two)

        return max(first_max, two)
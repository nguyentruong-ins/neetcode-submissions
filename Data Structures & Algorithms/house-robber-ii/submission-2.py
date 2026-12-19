class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        # first round
        first_rob = self.handle_rob(nums[:-1])

        # Second round
        second_rob = self.handle_rob(nums[1:])

        return max(first_rob, second_rob)

    def handle_rob(self, nums) -> int:
        one, two = 0, 0
        for num in nums:
            one, two = two, max(one + num, two)
        
        return two
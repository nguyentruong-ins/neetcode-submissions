class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []

        pre_prod = 1
        for num in nums:
            pre_prod = pre_prod * num
            output.append(pre_prod)

        post_prod = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] = post_prod * (1 if (i == 0) else output[i - 1])
            post_prod *= nums[i]

        return output
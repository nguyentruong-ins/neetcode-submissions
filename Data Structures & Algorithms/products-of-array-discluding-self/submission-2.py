class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        pre_prod = 1
        for num in nums:
            pre_prod = num * pre_prod
            output.append(pre_prod)

        post_prod = 1
        for i in range(len(nums) - 1, -1, -1):
            if (i == 0):
                output[i] = post_prod
            else:
                output[i] = output[i - 1] * post_prod
                post_prod = post_prod * nums[i]

        return output
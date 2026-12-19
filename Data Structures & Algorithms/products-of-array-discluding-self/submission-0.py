class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
            nums: [1, 2, 3, 4]
        """
        output = []

        pre_product = 1 
        for num in nums:
            pre_product *= num
            output.append(pre_product)
        
        pre_product = 1 
        for i in range(len(nums) - 1, -1, -1):
            output[i] = pre_product * (1 if (i == 0) else output[i - 1])
            pre_product *= nums[i]
        
        return output

            
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
        - Go from the left to right
        - Try with 2 nums first
        - Store the min/max product until that number -> update approriate
        """

        minProd, maxProd = 1, 1
        result = max(nums)

        for num in nums:
            # print(minProd, maxProd)
            if num == 0:
                minProd, maxProd = 1, 1
                continue
            else:
                minProd, maxProd = minProd * num, maxProd * num

            if minProd > maxProd:
                maxProd, minProd = minProd, maxProd

            if num < minProd:
                minProd = num
            elif num > maxProd:
                maxProd = num

            result = max(result, maxProd)

        return result 
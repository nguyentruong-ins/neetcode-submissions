class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
        - Go from the left to right
        - Try with 2 nums first
        - Store the min/max product until that number -> update approriate
        - Because the maxProd are always >= 1 so if there is a case all negative but one zero -> we can't get the right answer which is 0
         -> So we can set the result as the maximum of the nums array first and skip if the current num is 0 (since the minProd and maxProd will be reset -> it makes no sense if we update the result)
        """

        result = max(nums)
        minProd, maxProd = 1, 1

        for num in nums:
            # print(minProd, maxProd)
            if num == 0:
                minProd, maxProd = 1, 1
                continue

            tmp = minProd * num
            minProd = min(minProd * num, maxProd * num, num)
            maxProd = max(tmp, maxProd * num, num)

            result = max(result, maxProd)

        return result 
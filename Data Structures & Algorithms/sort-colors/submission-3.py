class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        id0, id2 = 0, len(nums) - 1

        i = 0
        while i <= id2:
            if nums[i] == 0:
                nums[i], nums[id0] = nums[id0], nums[i]
                id0 += 1
                i += 1
            elif nums[i] == 2:
                nums[i], nums[id2] = nums[id2], nums[i]
                id2 -= 1
            else:
                i += 1

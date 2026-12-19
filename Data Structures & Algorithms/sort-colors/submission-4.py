class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def swap(a, b):
            nums[a], nums[b] = nums[b], nums[a]

        l, r = 0, len(nums) - 1
        i = 0

        while i <= r:
            if nums[i] == 0:
                swap(i, l)
                i += 1
                l += 1
            elif nums[i] == 2:
                swap(i, r)
                r -= 1
            else:
                i += 1
                
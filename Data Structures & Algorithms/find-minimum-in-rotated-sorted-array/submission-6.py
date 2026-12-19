class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        result = nums[r]
        while (l <= r):
            mid = (l + r) // 2
            result = min(result, nums[l], nums[r], nums[mid])
            if (nums[mid] > nums[l] and nums[l] > nums[r]):
                l = mid + 1
            else:
                r = mid - 1

        return result
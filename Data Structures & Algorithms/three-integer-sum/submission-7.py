class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = []
        i = 0
        while (i < len(nums) - 2):
            l, r = i + 1, len(nums) - 1
            while (l < r):
                print(i, l, r)
                current_sum = nums[i] + nums[l] + nums[r]
                if (current_sum == 0):
                    new_ele = [nums[i], nums[l], nums[r]]
                    result.append(new_ele)
                    l += 1
                    while (l < r and nums[l - 1] == nums[l]):
                        l += 1
                elif (current_sum > 0):
                    r -= 1
                    while (l < r and nums[r + 1] == nums[r]):
                        r -= 1
                else:
                    l += 1
                    while (l < r and nums[l - 1] == nums[l]):
                        l += 1
            i += 1
            while (i + 1 < len(nums) and nums[i - 1] == nums[i]):
                i += 1
        return result
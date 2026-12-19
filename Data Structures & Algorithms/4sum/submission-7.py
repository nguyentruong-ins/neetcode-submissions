class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        nums.sort()

        for i in range(len(nums) - 1):
            # i > 0 makes sure we don't skip the first element if the consecutive elements start from start
            if i > 0 and nums[i - 1] == nums[i]: continue

            for j in range(i + 1, len(nums) - 1):
                # j > i + 1 makes sure we don't skip the first element if the consecutive elements start from start
                if j > i + 1 and nums[j - 1] == nums[j]: continue

                l, r = j + 1, len(nums) - 1
                while l < r:
                    total = nums[i] + nums[j] + nums[l] + nums[r]

                    if total == target:
                        ans.append([nums[i], nums[j], nums[l], nums[r]])

                        l += 1
                        r -= 1

                        while l < r and nums[l - 1] == nums[l]: l += 1
                        # while l < r and nums[r + 1] == nums[r]: r -= 1
                    elif total > target:
                        r -= 1
                    else:
                        l += 1

        return ans
        
"""
a + b + c + d == target

if we have a variable for saying we already found possible results?
"""

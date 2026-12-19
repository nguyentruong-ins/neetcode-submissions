class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        l = 0
        for r in range(k-1, len(nums)):
            max_in_list = max(nums[l : r + 1])
            result.append(max_in_list)

            l += 1
        
        return result
            
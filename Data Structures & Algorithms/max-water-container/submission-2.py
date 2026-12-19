class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max_water = 0
        while (l < r):
            print(l, r)
            current_water = min(heights[l], heights[r]) * (r - l)
            max_water = max(max_water, current_water)
            if (l < r and heights[l] <= heights[r]):
                l += 1
            elif (l < r and heights[l] > heights[r]):
                r -= 1

        return max_water
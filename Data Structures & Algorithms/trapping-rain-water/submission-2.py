class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        max_l, max_r = 0, 0
        max_area = 0

        while (l <= r):
            if max_l <= max_r:
                hold_area = max_l - height[l]
                max_l = max(max_l, height[l])
                l += 1
            else:
                hold_area = max_r - height[r]
                max_r = max(max_r, height[r])
                r -= 1
            max_area += hold_area if hold_area > 0 else 0

        return max_area
        
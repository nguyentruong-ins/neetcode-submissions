class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        height_stack = []
        max_area = 0
        for i, height in enumerate(heights):
            if not height_stack:
                height_stack.append((i, height))
            else:
                p = None
                while (height_stack and height_stack[-1][1] >= height):
                    p, h = height_stack.pop()
                    area = (i - p) * h
                    max_area = max(max_area, area)
                height_stack.append((i if p is None else p, height))
        


        for height in height_stack:
            area = height[1] * (len(heights) - height[0])
            max_area = max(max_area, area)
        
        return max_area
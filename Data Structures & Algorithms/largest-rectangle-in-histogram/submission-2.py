class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        for i, height in enumerate(heights):
            if not stack:
                stack.append((i, height))

            else:
                if (height >= stack[-1][1]):
                    stack.append((i, height))
                else:
                    while(stack and height < stack[-1][1]):
                        ele = stack.pop()
                        max_area = max(max_area, ele[1] * (i - ele[0]))

                    if (ele):
                        stack.append((ele[0], height))
                    else:
                        stack.append((i, height))
        print(stack)
        for ele in stack:
            max_area = max(max_area, (stack[-1][0] - ele[0] + 1)*ele[1])
        
        return max_area
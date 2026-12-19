class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        def backtrack(i, stack):

            # Stop condition
            current_area = stack[-1]*len(stack)

            if (i == len(heights) - 1):
                return current_area
            
            else:
                if (heights[i + 1] <= stack[-1]):
                    stack.append(heights[i + 1])
                    return max(current_area, backtrack(i + 1, stack))
                else:
                    first_case = max(current_area, backtrack(i + 1, [heights[i + 1]]))

                    stack.append(stack[-1])
                    second_case = max(current_area, backtrack(i + 1, stack))
                    return max(first_case, second_case)

        result = backtrack(0, [heights[0]])
        return result 

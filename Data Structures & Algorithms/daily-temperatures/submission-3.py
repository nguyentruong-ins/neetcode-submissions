class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        temp_stack = []

        for i, temp in enumerate(temperatures):
            while temp_stack and temp > temp_stack[-1][0]:
                comp_temp, comp_i = temp_stack.pop()
                result[comp_i] = i - comp_i

            temp_stack.append((temp, i))

        return result
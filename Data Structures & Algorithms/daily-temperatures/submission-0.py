class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = []

        for i in range(len(temperatures)):
            day_stack = []
            current_temp = temperatures[i]
            for j in range(i + 1, len(temperatures)):
                day_stack.append(temperatures[j])
                if (temperatures[j] > current_temp):
                    break
                elif (j == len(temperatures) - 1):
                    day_stack = []

            
            result.append(len(day_stack))


        return result
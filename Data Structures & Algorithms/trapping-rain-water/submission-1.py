class Solution:
    def trap(self, height: List[int]) -> int:
        max_l = []
        max_r = [0] * len(height)
        for i in range(len(height)):
            if not max_l:
                max_l.append(height[i])
            else:
                max_l.append(max(height[i], max_l[-1]))

        for i in range(len(height) - 1, -1, -1):
            if i == len(height) - 1:
                max_r[i] = height[i]
            else:
                max_r[i] = max(height[i], max_r[i + 1])
        

        print(height)
        print(max_l)
        print(max_r)

        max_area = 0
        for i in range(len(height)):
            hold_area = min(max_l[i], max_r[i]) - height[i]
            max_area += 0 if hold_area <= 0 else hold_area

        return max_area 
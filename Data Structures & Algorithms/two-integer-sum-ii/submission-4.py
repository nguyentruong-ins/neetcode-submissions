class Solution:
    def bin_search(self, l, r, nums, goal):
        ans = None
        while l <= r:
            m = (l + r) // 2
            if nums[m] == goal:
                ans = m
                r = m - 1
            elif nums[m] < goal:
                l = m + 1
            else:
                r = m - 1
        return ans

    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ans = []
        for i in range(len(numbers) - 1):
            goal = target - numbers[i]
            j = self.bin_search(i + 1, len(numbers) - 1, numbers, goal)
            if j is not None: ans = [i + 1, j + 1]
        
        return ans
        
"""
Requirements:
- find 2 different indexes -> id1 and id2 -> id1 < id2 and numbers[id1] + numbers[id2] == target

Questions:
- Clarifty input/output/logic
- Can we have duplicate numbers inside the list? -> only one exact match result

Naive solution:
- For each elements -> loop from that elements -> to last to find the suitable elements 
"""
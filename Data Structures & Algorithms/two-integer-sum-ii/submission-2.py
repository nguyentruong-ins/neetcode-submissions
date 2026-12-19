class Solution:
    # def bin_search(self, l, r, target):
    #     while 

    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ans = []
        for i in range(len(numbers)):
            goal = target - numbers[i]
            for j in range(i + 1, len(numbers)):
                if numbers[j] == goal: ans = [i + 1, j + 1]
        
        return ans
        
"""
Requirements:
- find 2 different indexes -> id1 and id2 -> id1 < id2 and numbers[id1] + numbers[id2] == target

Questions:
- Can we have duplicate numbers inside the list? -> different indexes but we could have multiple pairs of the same values?

Naive solution:
- For each elements -> loop from that elements -> to last to find the suitable elements 
"""
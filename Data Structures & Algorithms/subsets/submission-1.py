class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        def recursive(i: int) -> List[List[int]]:
            if i >= len(nums): return []
            if i == len(nums) - 1: return [[], [nums[i]]]
            
            subsets = recursive(i + 1)
            new_subsets = [item + [nums[i]] for item in subsets]

            return new_subsets + subsets
        
        if not nums: return []
        return recursive(0)
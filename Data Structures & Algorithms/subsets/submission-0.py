class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        def recursive(nums: List[int]) -> List[List[int]]:
            if not nums: return []
            if len(nums) == 1:
                return [[], [nums[0]]]
            
            subsets = recursive(nums[1:])

            new_subsets = [item + [nums[0]] for item in subsets]
            return new_subsets + subsets
        
        if not nums: return []
        return recursive(nums)
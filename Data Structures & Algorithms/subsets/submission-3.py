class Solution:
    def subsets_nguyen(self, nums: List[int]) -> List[List[int]]:

        def recursive(i: int) -> List[List[int]]:
            if i >= len(nums): return []
            if i == len(nums) - 1: return [[], [nums[i]]]
            
            subsets = recursive(i + 1)
            new_subsets = [item + [nums[i]] for item in subsets]

            return new_subsets + subsets
        
        if not nums: return []
        return recursive(0)

    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []
    
        def dfs(i: int):
            if i >= len(nums):
                print("Subset:", subset)
                result.append(subset.copy())
                return

            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)
        
        dfs(0)
        return result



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
            # If the index is out of the array's length 
            # -> We are approaching the leaf node of the tree 
            # -> add the leaf node to the result, then stop
            if i >= len(nums):
                result.append(subset.copy())
                return

            # The 1st branch: 
            # - Append the current element to the subset
            # - Continue to go to the leaf node
            subset.append(nums[i])
            dfs(i + 1)

            # The 2nd branch:
            # - Not do anything
            # - Continue to go to the leaf node
            subset.pop()
            dfs(i + 1)
        
        # Start from the first element of the tree
        dfs(0)
        return result



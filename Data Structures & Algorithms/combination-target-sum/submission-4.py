class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []

        def dfs(curr_sum: int):
            if curr_sum > target:
                return

            if curr_sum == target:
                result.append(subset.copy())
                return
            
            for num in nums:
                if not subset or num >= subset[-1]:
                    subset.append(num)
                    dfs(curr_sum + num)
                    subset.pop()
        
        dfs(0)
        return result

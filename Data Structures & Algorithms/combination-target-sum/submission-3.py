class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []

        def dfs(curr_sum: int):
            if curr_sum == target:
                result.append(subset.copy())
                return
                
            if curr_sum > target:
                return
            
            for num in nums:
                act = False
            
                if not subset:
                    act = True
                else:
                    last_ele = subset[-1]
                    if num >= last_ele:
                        act = True
                
                if act:
                    subset.append(num)
                    dfs(curr_sum + num)
                    subset.pop()
        
        dfs(0)
        return result

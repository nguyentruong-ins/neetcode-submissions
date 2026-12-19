class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []

        def dfs():
            curr_sum = sum(subset)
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
                    dfs()
                    subset.pop()
        
        dfs()
        return result

class Solution:
    def combinationSumNt(self, nums: List[int], target: int) -> List[List[int]]:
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

    def combinationSumFirst(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []

        def dfs(i: int, curr_sum: int):
            if curr_sum > target or i >= len(nums):
                return
            
            if curr_sum == target:
                result.append(subset.copy())
                return
            
            subset.append(nums[i])
            dfs(i, curr_sum + nums[i])

            subset.pop()
            dfs(i + 1, curr_sum)

        dfs(0, 0)
        return result




























    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []

        def dfs(i: int):
            if i >= len(nums): return
            
            curr_sum = sum(subset)
            if curr_sum > target: return

            if curr_sum == target:
                result.append(subset.copy())
                return

            subset.append(nums[i])
            dfs(i)

            subset.pop()
            dfs(i+1)

            return

        dfs(0)

        return result
    
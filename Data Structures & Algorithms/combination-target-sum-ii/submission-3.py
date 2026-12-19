class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []
        sorted_candidates = sorted(candidates)

        def dfs(i: int):
            curr_sum = sum(subset)
            if curr_sum > target: return
            if curr_sum == target:
                result.append(subset.copy())
                return
            if i >= len(sorted_candidates): return


            subset.append(sorted_candidates[i])
            dfs(i + 1)
            subset.pop()

            while i + 1 < len(sorted_candidates) and sorted_candidates[i] == sorted_candidates[i + 1]:
                i += 1
            dfs(i + 1)
        
        dfs(0)

        return result

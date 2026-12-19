class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        exists = set()
        subset = []
        sorted_candidates = sorted(candidates)

        def dfs(i: int):
            curr_sum = sum(subset)
            if curr_sum > target: return
            if curr_sum == target:
                if str(subset) not in exists:
                    exists.add(str(subset))
                    result.append(subset.copy())
                return

            if i >= len(sorted_candidates): return

            subset.append(sorted_candidates[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)
        
        dfs(0)

        return result

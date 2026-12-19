class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        cur = []
        # alreadyHave = set()

        candidates.sort()

        def backtrack(i, curTarget):
            if curTarget == 0:
                res.append(cur.copy())
                return
            elif i == len(candidates) or curTarget < 0:
                return
            
            cur.append(candidates[i])
            backtrack(i + 1, curTarget - candidates[i])
            cur.pop()

            # Only move if the next element is equal to the current element
            while i + 1 < len(candidates) and candidates[i+1] == candidates[i]:
                i += 1
            backtrack(i + 1, curTarget)

            return
        
        backtrack(0, target)

        return res
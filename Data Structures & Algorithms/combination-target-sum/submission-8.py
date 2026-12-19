class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
        Q: The numbers inside the array are unique/no duplicate?
        Q: How many integers can the array have?
        Q: We can choose one number many times
        Q: Will the array contain 0?

        """
        res = []
        cur = []

        def backtrack(i, curTarget):
            # print(f"Current array: {cur}")
            # print(f"Current target: {curTarget}")
            # print()

            if curTarget == 0:
                res.append(cur.copy())
                return
            elif curTarget < 0 or i == len(nums):
                return
            
            backtrack(i + 1, curTarget)

            cur.append(nums[i])
            backtrack(i, curTarget - nums[i])
            cur.pop()

            return
        
        backtrack(0, target)
        return res
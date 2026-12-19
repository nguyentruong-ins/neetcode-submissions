class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        """
        Q: how much number can the array have? -> 10 -> 2 ^ 10
        Q: What are the possible values for an array? -> -10 -> 10

        Naive: 
        - We can use recursive method 
            -> for each number, we can decide to include it or not include it in the result

        """
        res = []
        cur = []

        def backtrack(i):
            if i == len(nums):
                res.append(cur.copy())
                return
            
            # Not add the number
            backtrack(i + 1)

            # Add the number
            cur.append(nums[i])
            backtrack(i + 1)
            cur.pop()
        
            return
        
        backtrack(0)

        return res
            

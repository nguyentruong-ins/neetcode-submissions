class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        - The naive solution should be like:
            - having 2 loops that iterate through all the elements and calculate the water amount -> store the max
            -> n^2
        
        - We could use 2 pointers, initiate at head and tail of the array
        - At each step we will compare 2 next elements of both side to see which one will have higher amount of water after increasing
            - compare min(l, r - 1) vs min(l + 1, r)
        """
        l, r = 0, len(heights) - 1
        ans = 0

        while l < r:
            amount = min(heights[l], heights[r]) * (r - l)
            ans = max(ans, amount)

            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        
        return ans
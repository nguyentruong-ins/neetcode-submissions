class Solution:
    def trap(self, height: List[int]) -> int:
        """
        - have 2 pointers l, r
        - move each pointer inward -> move the smaller height pointer
            - if the left pointer moves from higher to lower position -> add the amount of water to the result -> the amount of water should be calculated using the maximum height from the beginning 
            - if the right pointer moves from higher to lower pos -> add the amount of water to the result -> the amount of water should be calculated using the maximum height from the beginning

        """
        ans = 0
        l, r = 0, len(height) - 1
        cur_max_left, cur_max_right = height[l], height[r]

        while l < r:
            cur_bar = min(cur_max_left, cur_max_right)
            if height[l] < height[r]:
                amt = max(0, cur_bar - height[l + 1])
                cur_max_left = max(cur_max_left, height[l + 1])
                l += 1
            else:
                amt = max(0, cur_bar - height[r - 1])
                cur_max_right = max(cur_max_right, height[r - 1])
                r -= 1
            ans += amt
        
        return ans
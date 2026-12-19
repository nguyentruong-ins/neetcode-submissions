class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        maxP = 0

        while (r < len(prices)):
            curP = prices[r] - prices[l]
            if curP < 0:
                l, r = r, r + 1
            else:
                maxP = max(maxP, curP)
                r += 1
        
        return maxP

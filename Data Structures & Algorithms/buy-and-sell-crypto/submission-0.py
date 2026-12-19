class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currMax = None
        maxProfit = 0
        for i in range(len(prices) - 1, -1, -1):
            if currMax is None:
                currMax = prices[i]
            else:
                currMax = max(prices[i], currMax)
                maxProfit = max(currMax - prices[i], maxProfit)

        return maxProfit
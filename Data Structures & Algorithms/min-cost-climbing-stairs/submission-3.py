class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        one, two = cost[-2], cost[-1]

        for i in range(2, n):
            one, two = cost[n - i - 1] + min(one, two), one
    
        return min(one, two)
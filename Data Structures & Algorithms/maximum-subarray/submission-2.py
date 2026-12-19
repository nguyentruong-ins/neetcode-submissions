class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        self.nums = nums
        self.curSum = nums[0]
        self.result = self.curSum

        # Use greedy algorithm to find the result
        self.runWithGreedy()
        
        return self.result
    
    def runWithGreedy(self):
        l, r = 0, 0
        while l <= r < len(self.nums) - 1:
            r += 1
            self.curSum += self.nums[r]

            if self.curSum < self.nums[r]:
                l = r
                self.curSum = self.nums[r]

            self.result = max(self.result, self.curSum)

        

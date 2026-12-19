class Solution:
    def canJump(self, nums: List[int]) -> bool:
        curPos = len(nums) - 1

        i = curPos
        while i > 0:
            i -= 1
            if curPos - i <= nums[i]:
                curPos = i
        
        if i == 0 and curPos - i <= nums[i]:
            return True
        
        return False

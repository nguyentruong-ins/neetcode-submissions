class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res,curSum = 0,0
        prefix = {0: 1}

        for n in nums:
            curSum += n
            target = curSum - k

            res += prefix.get(target, 0)
            prefix[curSum] = prefix.get(curSum, 0) + 1
        
        return res
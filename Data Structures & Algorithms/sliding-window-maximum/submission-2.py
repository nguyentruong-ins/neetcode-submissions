class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        monotonic_q = []
        result = []

        l = 0
        for r in range(len(nums)):
            if (r - l + 1 > k):
                # TODO
                if (monotonic_q and monotonic_q[0] == nums[l]):
                    monotonic_q.pop(0)

                l += 1
            
            while monotonic_q and monotonic_q[-1] < nums[r]:
                monotonic_q.pop()
            
            monotonic_q.append(nums[r])
            
            if (r - l + 1 == k):
                result.append(monotonic_q[0])

        return result

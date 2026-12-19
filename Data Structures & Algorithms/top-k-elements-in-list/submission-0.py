from heapq import heappush, heappop

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = defaultdict(int)
        heapl = []
        for num in nums:
            cnt[num] += 1
        for key in cnt.keys():
            heappush(heapl, [-cnt[key], key])

        print(heapl)

        result = []
        for i in range(k):
            result += [heappop(heapl)[1]]

        return result
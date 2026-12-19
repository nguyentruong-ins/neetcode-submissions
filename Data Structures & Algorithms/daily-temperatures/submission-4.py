class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        heap = []
        heapq.heapify(heap)

        for i, t in enumerate(temperatures):
            while heap and t > heap[0][0]:
                stackT, stackInd = heapq.heappop(heap)
                res[stackInd] = i - stackInd
            heapq.heappush(heap, (t, i))
        return res
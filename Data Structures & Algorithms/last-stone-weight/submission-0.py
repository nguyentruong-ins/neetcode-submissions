class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        q = []

        for stone in stones:
            heapq.heappush(q, stone * -1)

        while len(q) > 1:
            first, second = heapq.heappop(q) * -1, heapq.heappop(q) * -1

            if (first == second):
                continue
            
            new = first - second if first > second else second - first
            heapq.heappush(q, new * -1)
        
        return 0 if not q else q[0] * -1

            
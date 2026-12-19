class KthLargestFirst:

    def __init__(self, k: int, nums: List[int]):
        self.q = []
        self.k = k
        for ele in nums:
            heapq.heappush(self.q, ele)
            if len(self.q) > self.k:
                heapq.heappop(self.q)

    def add(self, val: int) -> int:
        heapq.heappush(self.q, val)
        if len(self.q) > self.k:
            heapq.heappop(self.q)

        return self.q[0]
        
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.q = []

        for num in nums:
            heapq.heappush(self.q, num)

            if len(self.q) > self.k:
                heapq.heappop(self.q)

    def add(self, val: int) -> int:
        heapq.heappush(self.q, val)
        if len(self.q) > self.k:
            heapq.heappop(self.q)
        
        return self.q[0]
        

class MedianFinderNt:

    def __init__(self):
        self.min_q = []
        self.max_q = []

    def addNum(self, num: int) -> None:
        finish = False
        if not self.min_q:
            heapq.heappush(self.min_q, num)
            finish = True

        if not finish:
            if not self.max_q:
                heapq.heappush(self.min_q, num)
                
                if len(self.min_q) - len(self.max_q) == 2:
                    ele = heapq.heappop(self.min_q)
                    heapq.heappush(self.max_q, ele * -1.0)
                elif len(self.max_q) - len(self.min_q) == 2:
                    ele = heapq.heappop(self.max_q) 
                
                finish = True

        if not finish:
            if num >= self.min_q[0]:
                heapq.heappush(self.min_q, num)
            else:
                heapq.heappush(self.max_q, num * -1)
            
            if len(self.min_q) - len(self.max_q) == 2:
                ele = heapq.heappop(self.min_q)
                heapq.heappush(self.max_q, ele * -1.0)
            elif len(self.max_q) - len(self.min_q) == 2:
                ele = heapq.heappop(self.max_q)
                heapq.heappush(self.min_q, ele * -1.0)
        
        print("Min Q:", self.min_q)
        print("Max Q:", self.max_q)

    def findMedian(self) -> float:
        l = len(self.min_q) + len(self.max_q)
        if l % 2 == 0:
            return (self.min_q[0] + self.max_q[0] * -1.0) / 2
        else:
            if len(self.min_q) > len(self.max_q): return self.min_q[0]
            else: 
                if self.max_q[0] == 0.0: return 0.0
                else: return self.max_q[0] * -1.0

class MedianFinder:
    def __init__(self):
        self.max_q, self.min_q = [], []

    def addNum(self, num: int) -> None:
        if self.max_q and num < self.max_q[0] * -1:
            heapq.heappush(self.max_q, num * -1)
        else:
            heapq.heappush(self.min_q, num)
        
        if len(self.min_q) - len(self.max_q) == 2:
            ele = heapq.heappop(self.min_q)
            heapq.heappush(self.max_q, ele * -1)
        elif len(self.max_q) - len(self.min_q) == 2:
            ele = heapq.heappop(self.max_q)
            heapq.heappush(self.min_q, ele * -1)
        
        print("MinQ:", self.min_q)
        print("MaxQ:", self.max_q)
        print("*******")

    def findMedian(self) -> float:
        if len(self.min_q) > len(self.max_q):
            return self.min_q[0]
        elif len(self.max_q) > len(self.min_q):
            return self.max_q[0] * -1
        
        return (self.min_q[0] + self.max_q[0] * -1) / 2.0

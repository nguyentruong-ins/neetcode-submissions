class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        q = []

        for point in points:
            distance = self.calculateDistance(point)
            heapq.heappush(q, (distance * -1.0, point))

            if len(q) > k:
                heapq.heappop(q)
        
        return [ele[1] for ele in q]

    def calculateDistance(self, point: List[int]) -> float:
        return math.sqrt(point[0]**2 + point[1]**2)

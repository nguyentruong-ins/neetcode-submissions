class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for point in points:
            dis = -1 * math.sqrt(point[0] ** 2 + point[1] ** 2)
            heapq.heappush(heap, [dis, point])
        
        while len(heap) > k:
            heapq.heappop(heap)
        
        return [ele[1] for ele in heap]
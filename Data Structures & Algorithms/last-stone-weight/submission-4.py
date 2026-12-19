class Solution:
    def lastStoneWeightNaive(self, stones: List[int]) -> int:
        """
        Naive:
        - sort the list descendant 
            -> get first 2 stones and calculate:
            -> remove all if both are destroy
            -> insert back if one is alive
            -> repeat until the len(stones) <= 1
        """

        while len(stones) > 1:
            stones = deque(sorted(stones, reverse=True))
            
            first, second = stones.popleft(), stones.popleft()

            if first == second:
                continue
            elif first > second:
                stones.appendleft(first - second)
            else:
                stones.append(second - first)
        
        return 0 if not stones else stones[0]

    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [stone * -1 for stone in stones] 
        heapq.heapify(heap)

        while len(heap) > 1:
            first, second = heapq.heappop(heap), heapq.heappop(heap)
            if first == second:
                continue

            heapq.heappush(heap, -1 * abs(first - second))
        
        return 0 if not heap else heap[0] * -1
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        result = max(piles)

        while (l <= r):
            mid = (l + r) // 2

            total_hours = 0
            for p in piles:
                total_hours += math.ceil(p/mid)
            
            print(l,r)
            print(mid)
            print(total_hours)
            if total_hours <= h:
                result = min(mid, result)
                r = mid - 1
            else:
                l = mid + 1

        return result
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        # l, r = 0, len(piles) - 1

        # while (l < r):
        #     mid = (l + r) // 2
        #     if (mid == l):
        #         break
                
        #     total_hours = 0
        #     for pile in piles:
        #         total_hours += math.ceil(pile/piles[mid])
            
        #     if (total_hours <= h):
        #         r = mid
        #     else:
        #         l = mid

        l_val, r_val = 1, piles[-1]

        total_hours = 0
        for pile_ in piles:
            total_hours += math.ceil(pile_/l_val)
        if (total_hours <= h):
            return l_val

        while (l_val < r_val):
            mid = (l_val + r_val) // 2
            if (mid == l_val):
                break

            total_hours = 0
            for pile_ in piles:
                total_hours += math.ceil(pile_/mid)

            if (total_hours <= h):
                r_val = mid
            else:
                l_val = mid
        
        return r_val
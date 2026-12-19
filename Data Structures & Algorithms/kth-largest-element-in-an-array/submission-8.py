class Solution:
    def findKthLargestMinHeap(self, nums: List[int], k: int) -> int:
        q = []

        for num in nums:
            heapq.heappush(q, num)

            if len(q) > k:
                heapq.heappop(q)

        return q[0]
        
    def findKthLargestQuickSelect(self, nums: List[int], k: int) -> int:
        kId = len(nums) - k
        def quickSelect(l, r):
            pivot = nums[r]
            i = l

            for j in range(l, r):
                if nums[j] < pivot:
                    nums[j], nums[i] = nums[i], nums[j]
                    i += 1
            
            nums[i], nums[r] = nums[r], nums[i]

            if kId > i: return quickSelect(i + 1, r)
            elif kId < i: return quickSelect(l, i - 1)
            else: return pivot 
        
        return quickSelect(0, len(nums) - 1)


    def findKthLargest(self, nums: List[int], k: int) -> int:
        kId = len(nums) - k
        def quickSelect(l: int, r: int):
            if l < r:
                pivot = nums[r]
                i = l

                for j in range(l, r):
                    if nums[j] < pivot:
                        nums[i], nums[j] = nums[j], nums[i]
                        i += 1
                
                nums[i], nums[r] = nums[r], nums[i]

                if kId > i: return quickSelect(i + 1, r)
                elif kId < i: return quickSelect(l, i - 1)
                else: return pivot

            if l == r: return nums[l]
            else: return -1

        
        return quickSelect(0, len(nums) - 1)













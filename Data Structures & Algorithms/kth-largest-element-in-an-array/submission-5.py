class Solution:
    def findKthLargestMinHeap(self, nums: List[int], k: int) -> int:
        q = []

        for num in nums:
            heapq.heappush(q, num)

            if len(q) > k:
                heapq.heappop(q)

        return q[0]
        
    def findKthLargest(self, nums: List[int], k: int) -> int:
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
            else: 
                print(nums)
                return pivot 
        
        return quickSelect(0, len(nums) - 1)



class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        we could use hashmap to store the freq of the elements
        - then do another round -> to input these elements into a heap -> so later we can pop
        - the overal time complexity can be:
            - freq calculation -> O(n)
            - insert
        """
        count = defaultdict(int)
        freqs = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] += 1
        for key in count.keys():
            freqs[count[key]].append(key) 
        
        ans = []
        target = k
        for i in range(len(nums), -1, -1):
            if len(freqs[i]) != 0:
                ans += freqs[i]
                target -= len(freqs[i])

                if len(ans) == k: break
        
        return ans



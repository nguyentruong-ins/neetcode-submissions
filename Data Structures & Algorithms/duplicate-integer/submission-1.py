class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        existed = {}
        for num in nums:
            try:
                existed_value = existed[num]
                return True
            except:
                existed[num] = 1

        return False
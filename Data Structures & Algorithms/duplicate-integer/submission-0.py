class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        existed = {}
        for num in nums:
            if num not in existed.keys():
                existed[num] = 1
            else:
                return True

        return False
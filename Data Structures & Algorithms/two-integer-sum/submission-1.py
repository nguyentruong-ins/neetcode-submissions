class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        exists = {}
        for i, num in enumerate(nums):
            exists[num] = i
        print(exists)
        for i, num in enumerate(nums):
            remain = target - num
            if remain in exists.keys():
                if (i != exists[remain]):
                    return [i, exists[remain]]
        return []
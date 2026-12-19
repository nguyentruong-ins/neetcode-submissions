class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []

        def recursive(lst: List[int], subset: List[int]):
            if len(lst) == 0:
                result.append(subset.copy())
                return
            
            for i in range(len(lst)):
                new_lst = lst[:i] + lst[i+1:]
                recursive(new_lst, subset + [lst[i]])
            
        recursive(nums, [])

        return result
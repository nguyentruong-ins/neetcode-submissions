class Solution:
    def permuteTree(self, nums: List[int]) -> List[List[int]]:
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
    
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [[]]

        perm = self.permute(nums[1:])
        result = []
        for element in perm:
            for i in range(len(element) + 1):
                new_ele = element.copy()
                new_ele.insert(i, nums[0])
                result.append(new_ele)
        
        return result


class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def dfs(lst: List[int]):
            curr_sum = sum(lst)
            if curr_sum == target:
                result.append(lst)
                return
                
            if curr_sum > target:
                return
            
            for num in nums:
                new_list = lst.copy()
                if not new_list:
                    new_list.append(num)
                    dfs(new_list)
                else:
                    last_ele = new_list[-1]
                    if num >= last_ele:
                        new_list.append(num)
                        dfs(new_list)
        
        dfs([])
        return result

class Solution:
    def twoSum(self, l, r, nums, target):
        ans = []
        while l < r:
            cur_sum = nums[l] + nums[r]
            if cur_sum == target:
                ans.append([nums[l], nums[r]])

                l = l + 1
                # r = r - 1

                # Skip the duplicate elements
                while l < r and nums[l] == nums[l - 1]:
                    l = l + 1
                
            elif cur_sum < target:
                l = l + 1
            else:
                r = r - 1
        return ans

    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        ans = []

        i = 0
        while i < len(nums):
            target = 0 - nums[i]
            twoSum = self.twoSum(i + 1, len(nums) - 1, nums, target)
            if len(twoSum) != 0:
                for s in twoSum:
                    ans.append([nums[i]] + s)
            
            i += 1
            while i < len(nums) and nums[i - 1] == nums[i]: i += 1

        return ans 
        

"""
Input -> array nums
Output -> 
    the list of all distint triplets that contains numbers can sum to 0
    in any order

Testcases:
-3, 1, 2, 4, -2, -1, 5, 7
-> output -> [[-3, -2, 5], [-3, 1, 2], [-3, -1, 4]]

Naive:
- Sort the array so we can process easier, if we pick 2 numbers -> then we come to a number that sum of all 3 > 0 -> we can stop
- pick 2 numbers -> find the last number in the array -> n^3
- For the last number -> we can use binary search for finding in log(n).
- or we can do like this:
    - The first number -> iterate through the array
    - The last 2 numbers -> use 2 pointers to find the target sum (that sum with the first number will be 0?)
    - Possibble Time Complexity could be nlogn
"""
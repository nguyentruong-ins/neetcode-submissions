class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow,fast = 0,0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if (slow == fast):
                break


        # p = (k - 2) * c + x
        # So if the first slow pointer move an integer number of the cycle
        # length -> it will meet the second pointer
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            
            if slow == slow2:
                return slow
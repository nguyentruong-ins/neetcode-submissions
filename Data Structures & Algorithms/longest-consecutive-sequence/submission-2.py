class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
            Use a set to put all the exsited nums into it. We then have to do some loops:
                - The first one will be responsible for putting num into the set
                - The second one will loop through the list again, for each element, continuesly find 
                    the consecutive element of current num -> find the max
        """
        exists = set()
        for num in nums:
            exists.add(num)
        
        max_length = 0
        for num in nums:
            if (num - 1) not in exists:
                current_length = 1
                current_ele = num + 1
                while current_ele in exists:
                    current_length += 1
                    current_ele += 1

                if current_length > max_length:
                    max_length = current_length
        
        return max_length
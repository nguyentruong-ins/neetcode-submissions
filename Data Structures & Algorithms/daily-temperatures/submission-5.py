class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        Q: what are the expected time/space complexity 
        Q: will the temp be duplicate?
        Q: The number of days after the `ith` day before a warmer temp appears
        Q: If there are multiple warmer temps -> get the smallest

        Naive:
        - 2 loops: -> O(n^2)
            - The 1st loop find the anchor day
            - The second loop finds the first warmer day

        Optimize:
        - if we iterate through the elements 
            -> store them back 
            -> when we find a suitable warmer day 
            -> process at a time?

            -> a monotonic data structure can help 
                -> since we can compare the current day 
                -> with the back of the monotonic ds 
                -> if the back is smaller -> we can process it
                -> if the back is higher/equal 
                    -> we know all the remaining is higher 
                    -> can't remove/process
        """
        ans = [0] * len(temperatures)
        mono_s = [] # store [i, t]
        for i, t in enumerate(temperatures): 
            while mono_s and mono_s[-1][1] < t:
                ans[mono_s[-1][0]] = i - mono_s[-1][0]
                mono_s.pop()
            mono_s.append([i, t])
                
        return ans
class MinStack:
    def __init__(self):
        self.stack = []
        self.dq = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)

        if self.dq and val <= self.dq[-1] or len(self.dq) == 0:
            self.dq.append(val)

    def pop(self) -> None:
        val = self.stack.pop()
        if self.dq and self.dq[-1] == val:
            self.dq.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.dq[-1]
        

"""
Q: are the values unique?
Q: Will the values contain only positive integers -> -2^31 <= val <= 2^31 - 1
Q: What are the expected time/space complexity -> O(1)
Q: Edge cases? The stack is empty and the pop, getMin, top are called?



can we use deque here?
ex: 1, 2, 0
push if the next element is larger/equal than the current back of the deque 
    -> insert into the deque

pop -> if the current element is equal to the front of the deque -> remove it too


hmm, if we do this way:
- pop the stack 
    -> will remove the most recently added elements but the deque already clear? 
    -> the deque should not be clear
"""
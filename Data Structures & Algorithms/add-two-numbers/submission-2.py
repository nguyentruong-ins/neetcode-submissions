# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        factor = 1
        first_num, second_num = 0, 0
        p1,p2 = l1,l2

        # Construct numbers
        while p1:
            first_num = first_num + p1.val * factor
            p1 = p1.next
            factor *= 10

        factor = 1
        while p2:
            second_num = second_num + p2.val * factor
            p2 = p2.next
            factor *= 10

        # Calculate the total
        total = first_num + second_num
        if (total == 0): return ListNode(0)

        # Construct the total
        dummy = ListNode(0)
        curr = dummy
        while total > 0:
            curr.next = ListNode(total % 10)
            curr = curr.next
            total  = total // 10
                
        return dummy.next

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        p1,p2,carry = l1,l2,0

        dummy = ListNode(0)
        curr = dummy
        while p1 or p2 or carry:
            val1 = 0 if not p1 else p1.val
            val2 = 0 if not p2 else p2.val
            total = val1 + val2 + carry

            val = total % 10
            carry = total // 10

            new_node = ListNode(val)
            curr.next = new_node
            curr = curr.next
            p1 = None if not p1 else p1.next
            p2 = None if not p2 else p2.next
        
        return dummy.next


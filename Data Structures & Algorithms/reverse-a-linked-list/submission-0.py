# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        
        if not head.next:
            return head
        
        cur,nxt = head,head.next

        while nxt is not None:
            tmp = nxt.next
            nxt.next = cur
            
            cur = nxt
            nxt = tmp

        head.next = None

        return cur
        

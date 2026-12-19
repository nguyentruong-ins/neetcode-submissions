# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        first,second = head,head

        # Let the second pointer go first
        while second and n > 1:
            second = second.next
            n -= 1

        # If the second pointer is None -> can't delete anything
        if (second is None):
            return head

        prev = None
        while second.next:
            prev = first
            first = first.next
            second = second.next
        
        if prev:
            prev.next = first.next
            first.next = None
        else: return first.next

        return head

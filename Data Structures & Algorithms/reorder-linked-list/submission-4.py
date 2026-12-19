# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find 2 halfs
        slow,fast = head, head.next
        while (fast and fast.next):
            fast = fast.next.next
            slow = slow.next
        
        # Reverse the second half
        first = head
        second = self.reverseList(slow.next)
        slow.next = None

        # Merge 2 halfs
        while second is not None:
            tmp1, tmp2 = first.next, second.next 
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2

        return

    def print_linked_list(self, head: Optional[ListNode]) -> None:
        current = head
        while current:
            print(current.val, end=" -> ")
            current = current.next
        print("None")

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp 
        
        return prev
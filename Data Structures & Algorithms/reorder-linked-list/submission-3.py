# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast = head,head
        while (fast.next and fast.next.next is not None):
            fast = fast.next.next
            slow = slow.next
        
        second = self.reverseList(slow.next)

        slow.next = None

        first = head

        while second is not None:
            tmp1 = first.next
            tmp2 = second.next 

            first.next = second
            second.next = tmp1

            first = tmp1
            second = tmp2

        return

    def print_linked_list(self, head: Optional[ListNode]) -> None:
        current = head
        while current:
            print(current.val, end=" -> ")
            current = current.next
        print("None")

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if (head is None): return head
        prev,curr = head,head.next
        prev.next = None

        while(curr is not None):
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        
        return prev
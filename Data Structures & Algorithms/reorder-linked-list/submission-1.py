# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if (head.next is None):
            return
            
        def findPreTail(curr_head: Optional[ListNode]):
            while curr_head.next.next is not None:
                curr_head = curr_head.next

            return curr_head

        curr = head
        pre_tail = findPreTail(curr)
        
        while curr.next is not None:
            tmp = curr.next
            curr.next = pre_tail.next
            pre_tail.next.next = tmp
            pre_tail.next = None


            # self.print_linked_list(head)

            curr = tmp
            if (curr.next is None):
                break
            
            pre_tail = findPreTail(curr)
            if (curr == pre_tail):
                break
        return

        
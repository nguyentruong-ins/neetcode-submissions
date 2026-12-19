# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if (list1 is None): return list2
        if (list2 is None): return list1

        curr1, curr2 = (list1, list2) if list1.val < list2.val else (list2, list1)

        result = curr1

        while curr1 is not None:
            if curr1.next is None:
                curr1.next = curr2
                break

            elif curr2 is not None and (curr1.next.val >= curr2.val):
                tmp = curr1.next
                curr1.next = curr2
                curr2 = curr2.next
                curr1.next.next = tmp

            curr1 = curr1.next
        
        return result
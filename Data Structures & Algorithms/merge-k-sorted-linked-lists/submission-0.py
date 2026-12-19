# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        if (len(lists) == 1):
            return lists[0]
        
        if (len(lists) == 2):
            return self.merge2Lists(lists[0], lists[1])
        
        curr_k = len(lists) // 2
        first_list = self.mergeKLists(lists[0:curr_k])
        second_list = self.mergeKLists(lists[curr_k:])
        
        return self.merge2Lists(first_list, second_list)

    def merge2Lists(self, first: Optional[ListNode], second: Optional[ListNode]) -> Optional[ListNode]:
        dummy_list = ListNode()

        current = dummy_list
        p1,p2 = first,second
        while p1 and p2:
            if (p1.val < p2.val):
                current.next = p1
                p1 = p1.next
            else:
                current.next = p2
                p2 = p2.next
        

            current = current.next
        
        current.next = p1 if p1 else p2

        return dummy_list.next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        """
            1 -> 2 -> 3 -> 4 -> 5 -> 6
        """
        dummy = ListNode()
        dummy.next = head

        curr_dummy = dummy
        curr = head
        while curr:
            check_point = curr
            curr, remaining_k = self.reverse(curr, k)

            if remaining_k == 0:
                curr_dummy.next = curr
                curr_dummy = check_point
                curr = check_point.next

            else:
                curr, _ = self.reverse(curr, k)
                break

        return dummy.next
    
    def reverse(self, head: Optional[ListNode], k: int) -> (Optional[ListNode], int):
        prev = None
        curr = head

        while curr and k > 0:
            tmp = curr.next
            curr.next = prev
            prev = curr

            k -= 1
            curr = tmp

        head.next = curr
        
        return (prev, k)

    def printList(self, head: Optional[ListNode]):
        curr = head
        while (curr):
            print(curr.val, end=" -> ")
            curr = curr.next
        print("None")

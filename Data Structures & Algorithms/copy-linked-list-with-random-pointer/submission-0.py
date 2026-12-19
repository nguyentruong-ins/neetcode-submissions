"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if (not head):
            return head
        
        node_map = {}
        dummy_head = Node(0, None, None)

        copied_curr = dummy_head
        curr = head
        while curr:
            new_node = Node(curr.val, None, None)
            node_map[curr] = new_node

            copied_curr.next = new_node
            copied_curr = copied_curr.next

            curr = curr.next

        curr = head
        copied_curr = dummy_head.next
        while curr:
            copied_curr.random = None if not curr.random else node_map[curr.random]
            curr = curr.next
            copied_curr = copied_curr.next

        return dummy_head.next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None: return []
        
        result = []
        stack = deque([root])

        while stack:
            result.append(stack[-1].val)

            new_stack = deque([])
            while stack:
                curr = stack.popleft()
                if curr.left:
                    new_stack.append(curr.left)
                if curr.right:
                    new_stack.append(curr.right)
                

            stack = new_stack
        
        return result
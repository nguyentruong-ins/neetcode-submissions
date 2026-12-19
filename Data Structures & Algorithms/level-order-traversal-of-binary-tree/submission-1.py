# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None: return []

        stack = deque([root])
        result = []
        while stack:
            curr_res = []
            new_stack = deque([])

            while stack:
                curr = stack.popleft()
                curr_res.append(curr.val)

                if curr.left:
                    new_stack.append(curr.left)
                if curr.right:
                    new_stack.append(curr.right)
            
            result.append(curr_res)
            stack = new_stack
        
        return result
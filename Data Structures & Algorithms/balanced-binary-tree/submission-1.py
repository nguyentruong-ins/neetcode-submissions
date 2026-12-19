# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None: return True

        m = {None:0}
        stack = [root]
        while stack:
            curr = stack[-1]
            
            if curr.left and curr.left not in m:
                stack.append(curr.left)
            elif curr.right and curr.right not in m:
                stack.append(curr.right)
            else:
                stack.pop()

                if abs(m[curr.left] - m[curr.right]) > 1:
                    return False
                m[curr] = max(m[curr.left], m[curr.right]) + 1
        
        return True
        
    
    

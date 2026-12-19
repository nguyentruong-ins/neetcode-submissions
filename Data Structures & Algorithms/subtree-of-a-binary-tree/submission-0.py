# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not (root or subRoot): return True
        if subRoot is None: return False

        stack = [root]
        while stack:
            n = stack.pop()

            if (n.val == subRoot.val):
                if self.isSameTree(n, subRoot):
                    return True

            if n.right:
                stack.append(n.right)
            if n.left:
                stack.append(n.left)

        return False


    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not (p or q): return True
        elif not (p and q): return False

        stack = [(p, q)]

        while stack:
            n1, n2 = stack.pop()

            if not (n1 or n2):
                pass
            elif not (n1 and n2) or (n1.val != n2.val):
                return False
            else:
                stack.append((n1.right, n2.right))
                stack.append((n1.left, n2.left))
            
        
        return True
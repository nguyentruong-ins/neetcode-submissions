# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.result = []
        
        def recursive(root: Optional[TreeNode]):
            if root is None: return

            if root.left:
                recursive(root.left)
                # self.result.append(root.left.val)
            
            self.result.append(root.val)

            if root.right:
                recursive(root.right)
                # self.result.append(root.right.val)

            return

        recursive(root)

        return self.result[k - 1]
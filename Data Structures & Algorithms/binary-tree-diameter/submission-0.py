# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        """
            The maximum diameter of a node is equal
             to the sum of maximum height of each of its subtree
        """
        def recursive(root: Optional[TreeNode], max_diameter = 0) -> (int, int):
            if root is None:
                return (0, 0)
                
            left_h, left_max_d = recursive(root.left)
            right_h, right_max_d = recursive(root.right)

            current_max_d = max(left_h + right_h, left_max_d, right_max_d)
            current_h = max(left_h, right_h)

            return current_h + 1, current_max_d

        h, d = recursive(root)

        return d
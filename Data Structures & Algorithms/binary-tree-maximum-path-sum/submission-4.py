# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.result = -10**6

        def dfs(root: Optional[TreeNode]) -> int:
            if root is None: return 0

            left_val = dfs(root.left)
            right_val = dfs(root.right)

            path_sum = root.val
            path_sum += max(left_val, 0)
            path_sum += max(right_val, 0)
            
            self.result = max(path_sum, self.result)

            return max(max(left_val, right_val) + root.val, root.val)

        self.result = max(dfs(root), self.result)

        return self.result
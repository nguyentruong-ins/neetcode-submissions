# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        result = 0

        max_map = {root: root.val - 1}
        stack = [root]

        while stack:
            node = stack.pop()
            node_max = max_map[node]

            if node_max <= node.val:
                result += 1
            
            node_max = max(node.val, node_max)
            if node.right:
                max_map[node.right] = node_max
                stack.append(node.right)

            if node.left:
                max_map[node.left] = node_max
                stack.append(node.left)
        return result

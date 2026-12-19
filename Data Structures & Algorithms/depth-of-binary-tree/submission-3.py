# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepthRecursiveDfs(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node: return 0

            return 1 + max(dfs(node.left), dfs(node.right))
        
        return dfs(root)

    def maxDepthIterativeDfs(self, root: Optional[TreeNode]) -> int:
        s = [[root, 1]]
        res = 0

        while s:
            n, d = s.pop()

            if n:
                res = max(res, d)
                s.append([n.left, d + 1])
                s.append([n.right, d + 1])
        
        return

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None: return 0

        q = deque([root])
        level = 0

        while q:
            for i in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            level += 1
        
        return level
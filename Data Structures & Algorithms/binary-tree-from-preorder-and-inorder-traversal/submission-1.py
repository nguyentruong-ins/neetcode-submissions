# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder or not inorder: return None

        root = TreeNode(preorder[0])

        root_id = 0
        for i in range(len(inorder)):
            if inorder[i] == root.val:
                root_id = i
                break
        
        root.left = self.buildTree(preorder[1 : root_id + 1], inorder[:root_id])
        root.right = self.buildTree(preorder[root_id + 1:], inorder[root_id + 1:])

        return root
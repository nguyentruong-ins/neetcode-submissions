# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        result = None
        def recursive(preorder: List[int], inorder: List[int], node: TreeNode) -> TreeNode:
            if len(inorder) == 0: return None

            print(preorder)
            print(inorder)
            print("########")

            node.val = preorder[0]

            mid_id = 0
            for i in range(len(inorder)):
                if inorder[i] == preorder[0]:
                    mid_id = i
                    break

            left = inorder[:mid_id]
            right = inorder[mid_id + 1:]

            left_length = len(left)
            node.left = recursive(preorder[1:left_length + 1], left, TreeNode())
            node.right = recursive(preorder[left_length + 1:], right, TreeNode())

            return node
        
        root = recursive(preorder, inorder, TreeNode())

        return root
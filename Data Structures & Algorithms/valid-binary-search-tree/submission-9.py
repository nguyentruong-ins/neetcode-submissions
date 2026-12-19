# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None: return False
        stack = [root]
        memory = {root: (None, None)}
        
        while stack:
            node = stack.pop()
            min_val, max_val = memory[node]
            print("Current Node:", node.val)
            print("Range: " + "(" + str(min_val), ", " + str(max_val) + ")")

            if node.right:
                print("Right node: ", node.right.val)
                if max_val is not None and node.right.val >= max_val:
                    return False
                if node.right.val <= node.val:
                    return False

                stack.append(node.right)
                memory[node.right] = (node.val, max_val)

            if node.left:
                print("Left node: ", node.left.val)
                if min_val is not None and node.left.val <= min_val:
                    return False
                if node.left.val >= node.val:
                    return False
                
                stack.append(node.left)
                memory[node.left] = (min_val, node.val)
        
            print("******")

        return True

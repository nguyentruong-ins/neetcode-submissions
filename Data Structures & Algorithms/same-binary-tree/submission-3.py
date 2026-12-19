# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not (p or q):
            return True
        elif not (p and q):
            return False

        stack_1 = deque([p])
        stack_2 = deque([q])

        while stack_1 and stack_2:
            n1 = stack_1.popleft()
            n2 = stack_2.popleft()

            if (n1.val != n2.val):
                return False
            
            if (n1.left and n2.left):
                stack_1.append(n1.left)
                stack_2.append(n2.left)
            elif not (n1.left or n2.left):
                pass
            else:
                return False
            
            if (n1.right and n2.right):
                stack_1.append(n1.right)
                stack_2.append(n2.right)
            elif not (n1.right or n2.right):
                pass
            else:
                return False


        return True

            
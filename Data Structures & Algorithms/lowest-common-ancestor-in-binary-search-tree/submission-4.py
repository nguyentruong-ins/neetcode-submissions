# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestorNaive(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        self.result = TreeNode()
        self.found = False

        def recursive(root: Optional[TreeNode], p: TreeNode, q: TreeNode) -> (bool, bool):
            if root is None: return (False, False)

            l_meet_p, l_meet_q = recursive(root.left, p, q)
            r_meet_p, r_meet_q = recursive(root.right, p, q)
            
            meet_p = (root.val == p.val) or l_meet_p or r_meet_p
            meet_q = (root.val == q.val) or l_meet_q or r_meet_q

            if (not self.found) and (meet_p and meet_q):
                self.result = root
                self.found = True
            
            if (not self.found) and (meet_q and meet_p):
                self.result = root
                self.found = True

            # print("Current Node", root.val)
            # print("Meet p", meet_p)
            # print("Meet q", meet_q)
            return meet_p, meet_q
        
        recursive(root, p, q)

        return self.result

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        curr = root
        while curr:
            if p.val >= curr.val and q.val >= curr.val:
                if p.val == curr.val:
                    return p
                elif q.val == curr.val:
                    return q
                curr = curr.right
                continue

            elif p.val <= curr.val and q.val <= curr.val:
                if p.val == curr.val:
                    return p
                elif q.val == curr.val:
                    return q
                curr = curr.left
                continue

            return curr


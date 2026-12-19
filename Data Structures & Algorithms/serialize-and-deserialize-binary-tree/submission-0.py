# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        stack = [root]
        serialized_tree = ""
        while stack:
            node = stack.pop()

            if node is None:
                serialized_tree += ";"
                continue
            else:
                serialized_tree += str(node.val) + ";"
            
            stack.append(node.right)
            stack.append(node.left)
        
        return serialized_tree
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        nodes = deque([])
        buff = ""
        for c in data:
            if c  == ';':
                if not buff:
                    nodes.append(None)
                else:
                    nodes.append(int(buff))
                    buff = ""
            else:
                buff += c

        self.nodes = nodes
        
        def build_tree():
            if not nodes:
                return None
            
            node = self.nodes.popleft()

            if node is None:
                return None

            root = TreeNode(node)
            root.left = build_tree()
            root.right = build_tree()

            return root
                
        return build_tree()
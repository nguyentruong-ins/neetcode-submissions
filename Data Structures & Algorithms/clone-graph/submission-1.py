"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraphNt(self, node: Optional['Node']) -> Optional['Node']:
        """
            - We will need a map to store the value -> the object 
            - We will need a queue to store all of the unprocessed nodes
            - From the first node -> we can find all of the adjacent nodes of that node
            - for each node 
                -> get the object of that value -> if can not find -> create a new object
                -> find all of the neigbors
                -> if the node is not processed -> at to the map and to the queue 
        """
        if not node: return node

        memory = {node.val: Node(node.val)}
        queue = [node]

        while queue:
            curr = queue.pop()
            currNode = memory[curr.val]

            for neighbor in curr.neighbors:
                if neighbor.val not in memory:
                    memory[neighbor.val] = Node(neighbor.val)
                    queue.append(neighbor)

                currNode.neighbors.append(memory[neighbor.val])

        return memory[node.val]
    
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        nodes = {}

        def dfs(curr: Optional['Node']):
            if not curr:
                return None
            
            if curr.val in nodes:
                return nodes[curr.val]

            currNode = Node(curr.val)
            nodes[curr.val] = currNode

            for neighbor in curr.neighbors:
                neighborNode = dfs(neighbor)

                if neighborNode:
                    currNode.neighbors.append(neighborNode)
            
            return currNode

        return dfs(node)


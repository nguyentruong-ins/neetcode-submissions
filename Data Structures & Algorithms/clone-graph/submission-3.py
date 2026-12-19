"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
    """
    
"""
Q: Will the value of the node be equal to its index? node at index 1 will have value 1, and so on
Q: If the node 1 -> has neighbors: 2, 3
    - when we goes to the node 2 -> its neighbor will include 1 and might include other nodes right?
Q: Will the values be duplicate?
Q: Will the graph contain loop/self-loop?


Naive:
- Go from the current node 
    -> go DFS 
        -> need to check if the node is already traverse or not 
        -> if not we go on that node
        -> else we add to the list

"""
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visit = {}
        
        def dfs(cur):
            if cur is None: return None
            if cur.val in visit:
                return visit[cur.val]
            
            visit[cur.val] = Node(cur.val)
            neighbors = []
            for n in cur.neighbors:
                nxt = dfs(n)
                if nxt is not None:
                    neighbors.append(nxt)

            visit[cur.val].neighbors = neighbors
            return visit[cur.val]
        
        return dfs(node)



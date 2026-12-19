class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = {}
        rank = {}

        def find(n):
            if n not in parent:
                parent[n] = n 
                rank[n] = 1

            cur = n
            while cur != parent[cur]:
                cur = parent[cur]
            
            return cur
        
        def union(n1, n2):
            p1 = find(n1)
            p2 = find(n2)

            if p1 == p2:
                return 0

            if rank[p1] > rank[p2]:
                parent[p2] = parent[p1]
                rank[p1] += rank[p2]
            else:
                parent[p1] = parent[p2]
                rank[p2] += rank[p1]
            
            return 1

        result = [] 
        for n1, n2 in edges:
            if union(n1, n2) == 0:
                result = [n1, n2]
        
        return result
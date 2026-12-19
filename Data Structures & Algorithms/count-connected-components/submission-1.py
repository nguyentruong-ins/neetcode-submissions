class Solution:
    def countComponentsDfs(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for i in range(n)]
        for start, end in edges:
            graph[start].append(end)
            graph[end].append(start)
        
        visit = set()
        def dfs(node: int, prev: int):
            if node in visit:
                return
            
            visit.add(node)
            for child in graph[node]:
                if child == prev:
                    continue
                
                dfs(child, node)
            
            return
        
        result = 0
        for node in range(n):
            if node not in visit:
                result += 1
                dfs(node, -1)
            
        return result

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parents = [i for i in range(n)]
        rank = [1] * n

        def find(node):
            cur = node
            while cur != parents[cur]:
                parents[cur] = parents[parents[cur]]
                cur = parents[cur]
            
            return cur
        
        def union(n1, n2):
            p1 = find(n1)
            p2 = find(n2)
        
            if p1 == p2: 
                return 0
            
            if rank[p1] > rank[p2]:
                parents[p2] = p1
                rank[p1] += rank[p2]
            else:
                parents[p1] = p2
                rank[p2] += rank[p1]
                
            return 1
        
        res = n
        for n1, n2 in edges:
            res -= union(n1, n2)

        return res
            
            







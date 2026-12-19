class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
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
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
            - Need to create a graph first
        """
        graph = {ele: [] for ele in range(n)}
        for start, end in edges:
            graph[start].append(end)
            graph[end].append(start)
        

        visit = set()
        def dfs(node: int, prev: int):
            if node in visit:
                return False
            
            visit.add(node)
            for child in graph[node]:
                if child == prev:
                    continue
                if not dfs(child, node):
                    return False
            
            return True

        return dfs(0, -1) and len(visit) == n

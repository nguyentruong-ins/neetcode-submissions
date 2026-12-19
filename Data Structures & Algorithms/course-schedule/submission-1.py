class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        """
        # Map of node to its children
        graphMap = {}
        for first, second in prerequisites:
            if first in graphMap:
                graphMap[first].append(second)
            else:
                graphMap[first] = [second]

        def dfs(node, visit):
            if node in visit:
                return False

            if node not in graphMap:
                return True
            
            visit.add(node)
            for child in graphMap[node]:
                if not dfs(child, visit):
                    return False
            
            return True
        
        for start in graphMap.keys():
            visit = set()
            if not dfs(start, visit):
                return False

        return True
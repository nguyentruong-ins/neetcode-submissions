class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        """
            We will have a set to know which land is processed

            for each cell 
                -> check if it is a land an is not processed before 
                -> dfs to find all the adjacent lands
                -> calculate the area
        """
        result = 0
        processed = set()
        l, w = len(grid), len(grid[0])

        def dfs(i, j) -> int:
            if (i, j) in processed or (i >= l or i < 0) or (j >= w or j < 0) or grid[i][j] == 0:
                return 0
            
            processed.add((i, j))
            
            return 1 + dfs(i, j + 1) + dfs(i, j - 1) + dfs(i + 1, j) + dfs(i - 1, j)


        for i in range(l):
            for j in range(w):
                if (i, j) not in processed and grid[i][j] == 1:
                    area = dfs(i, j)
                    result = max(area, result)
        
        return result

        
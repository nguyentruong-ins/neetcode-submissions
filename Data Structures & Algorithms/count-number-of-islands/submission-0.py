class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
            - for each cell 
                -> check if is water -> pass
                -> is island (and not in the set) +1 -> continue check connecting island -> add to a set ->
        """
        result = 0
        processed = set()

        H,W = len(grid), len(grid[0])

        def dfs(i, j):
            if (i < 0 or i >= H) or (j < 0 or j >= W):
                return
            elif (i, j) in processed:
                return
            
            if grid[i][j] == "1":
                processed.add((i, j))

                dfs(i + 1, j)
                dfs(i, j + 1)
                dfs(i - 1, j)
                dfs(i, j - 1)

            return

        for i in range(H):
            for j in range(W):
                if (i, j) not in processed and grid[i][j] == "1":
                    result += 1
                    dfs(i, j)
        
        return result

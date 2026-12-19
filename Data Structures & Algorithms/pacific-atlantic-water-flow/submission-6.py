class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pac, alt = set(), set()

        def dfs(i, j, visit, prevHeight):
            if ((i, j) in visit or 
                i < 0 or j < 0 or
                i >= ROWS or j >= COLS or 
                heights[i][j] < prevHeight):
                return
            
            visit.add((i, j))
            dfs(i + 1, j, visit, heights[i][j])
            dfs(i - 1, j, visit, heights[i][j])
            dfs(i, j + 1, visit, heights[i][j])
            dfs(i, j - 1, visit, heights[i][j])
        
        for i in range(ROWS):
            dfs(i, 0, pac, heights[i][0])
            dfs(i, COLS - 1, alt, heights[i][COLS - 1])
        
        for j in range(COLS):
            dfs(0, j, pac, heights[0][j])
            dfs(ROWS - 1, j, alt, heights[ROWS - 1][j])
        
        res = []
        for i in range(ROWS):
            for j in range(COLS):
                if (i, j) in pac and (i, j) in alt:
                    res.append((i, j))
        
        return res

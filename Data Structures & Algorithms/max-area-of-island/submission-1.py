class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        """
        Q: The 0 and 1 are number or string?

        - Iterate through the elements in row/col:
            - run into a `1` element -> recursively traverse the area and sum the size
        
        - Recursive:
            - if the current element is out of range ROWS, COLS -> return 0
            - if the current element is `0` -> return 0
            - if the current element is already visited -> return 0

            - add the element to the visit + return 1 + call to other edges
        """
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()
        area = 0

        def calArea(i, j):
            if i < 0 or i >= ROWS or j < 0 or j >= COLS or (i, j) in visit:
                return 0
            if grid[i][j] == 0: return 0

            visit.add((i, j))
            return 1 + calArea(i + 1, j) + calArea(i, j + 1) + calArea(i - 1, j) + calArea(i, j - 1)


        for i in range(ROWS):
            for j in range(COLS):
                if (i, j) not in visit and grid[i][j] == 1:
                    cur = calArea(i, j)
                    area = max(area, cur)
        
        return area

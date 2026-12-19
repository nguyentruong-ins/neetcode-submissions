class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        Q: The element can only be '1' or '0'
        Q: The edge are water

        Naive:
        - We can iterate through the elements inside the array
            - If we run into a '1' 
                -> increase the ans by one
                -> recursively traverse through other edges of the element () 
                    -> mark visit if the element is '1'
            - else -> skip
        """
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()

        def traverse(i, j):
            if (i >= ROWS or i < 0) or (j < 0 or j >= COLS) or (i, j) in visit:
                return
            
            if grid[i][j] == '1': visit.add((i, j))
            else: return

            traverse(i + 1, j)
            traverse(i, j + 1)
            traverse(i - 1, j)
            traverse(i, j - 1)

            return

        ans = 0

        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == '1' and (i, j) not in visit:
                    ans += 1
                    traverse(i, j)
        
        return ans


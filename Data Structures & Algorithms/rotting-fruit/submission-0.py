class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
            Can we have a queue of rotten fruits.
            We will have a while loop -> for each loop 
                - we will pop all the fruit from the current queue 
                - for each popped fruit we will find all of the adjacent fruits and push them to the queue
        """
        ROWS, COLS = len(grid), len(grid[0])
        rottensCount = 0
        rottens = deque()
        processed = set()
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] in set([1, 2]):
                    rottensCount += 1

                if grid[i][j] == 2:
                    rottens.append((i, j))
                    processed.add((i, j))
        
        def visit(i, j):
            if (i, j) in processed or (i < 0 or i >= ROWS) or (j < 0 or j >= COLS):
                return

            if grid[i][j] == 1:
                processed.add((i, j))
                rottens.append((i, j))

        minutes = 0
        while rottens and len(processed) != rottensCount:
            print("Rottens", rottens)
            currLength = len(rottens)
            for _ in range(currLength):
                (i, j) = rottens.popleft()

                visit(i + 1, j)
                visit(i - 1, j)
                visit(i, j + 1)
                visit(i, j - 1)
            
            minutes += 1

        return -1 if len(processed) != rottensCount else minutes


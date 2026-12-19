class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        notSurrounds = set()
        moves = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        def dfs(i, j):
            if (i < 0 or i >= ROWS or
                j < 0 or j >= COLS or
                board[i][j] == "X" or 
                (i, j) in notSurrounds):
                return
            
            notSurrounds.add((i, j))

            # Try to move around
            [dfs(i + ele[0], j + ele[1]) for ele in moves]

        # First loop to check for all the connected O that can be reached from the outlined O
        for i in range(ROWS):
            dfs(i, 0)
            dfs(i, COLS - 1)
        
        for j in range(COLS):
            dfs(0, j)
            dfs(ROWS - 1, j)

        # Second loop to update all the un-connected O
        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == "O" and (i, j) not in notSurrounds:
                    board[i][j] = "X"
        

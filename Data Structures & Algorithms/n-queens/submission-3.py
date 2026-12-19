class Solution:
    def solveNQueensNt(self, n: int) -> List[List[str]]:
        result = []
        subset = []

        def dfs(i: int, block_moves: set):
            if i == n:
                result.append(subset.copy())
                return
            
            for j in range(n):
                if (i, j) not in block_moves:
                    temp = block_moves.copy()
                    
                    for k in range(n):
                        temp.add((i, k))
                        temp.add((k, j))
                        
                        if i + k < n and j + k < n:
                            temp.add((i + k, j + k))
                        if i + k < n and j - k >= 0:
                            temp.add((i + k, j - k))
                        if i - k >= 0 and j - k >= 0:
                            temp.add((i - k, j - k))
                        if i - k >= 0 and j + k < n:
                            temp.add((i - k, j + k))
                    
                    subset.append((i, j))
                    dfs(i + 1, temp)
                    subset.pop()
        
        dfs(0, set())
        result_board = []
        for sol in result:
            board = []
            for i in range(n):
                line = ""
                for j in range(n):
                    if (i, j) in sol:
                        line += "Q"
                    else:
                        line += "."
                board.append(line)

            result_board.append(board)
        
        return result_board

    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        board = [["."] * n for i in range(n)]

        cols = set()
        posDiags = set() 
        negDiags = set()

        def dfs(r: int):
            if r == n:
                copy = ["".join(row) for row in board]
                result.append(copy)
                return
            
            for c in range(n):
                if c in cols or (r + c) in posDiags or (r - c) in negDiags:
                    continue
                
                cols.add(c)
                posDiags.add(r + c)
                negDiags.add(r - c)
                board[r][c] = "Q"

                dfs(r + 1)

                cols.remove(c)
                posDiags.remove(r + c)
                negDiags.remove(r - c)
                board[r][c] = "."
        dfs(0)
        return result

    def solveNQueens(self, n: int) -> List[List[str]]:
        cols = set()
        posDiags = set()
        negDiags = set()

        result = []
        board = [["."] * n for i in range(n)]

        def dfs(r: int):
            if r == n:
                copy = ["".join(row) for row in board]
                result.append(copy)
                return
            
            for c in range(n):
                if (c in cols or 
                    (r - c) in negDiags or 
                    (r + c) in posDiags):
                    continue
                
                cols.add(c)
                negDiags.add(r - c)
                posDiags.add(r + c)
                board[r][c] = "Q"

                dfs(r + 1)

                cols.remove(c)
                negDiags.remove(r - c)
                posDiags.remove(r + c)
                board[r][c] = "."
            
        dfs(0)
        return result

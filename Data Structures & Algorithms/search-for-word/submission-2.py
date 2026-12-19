class Solution:
    def existNt(self, board: List[List[str]], word: str) -> bool:
        self.result = False
        passed = set()

        def dfs(i: int, j: int, c_idx: str) -> bool:
            
            if (i, j) in passed:
                return
            
            if c_idx >= len(word):
                self.result = True
                return

            if board[i][j] != word[c_idx]:
                return

            passed.add((i, j))
            if i > 0:
                dfs(i - 1, j, c_idx + 1)
            if j < len(board[i]) - 1:
                dfs(i, j + 1, c_idx + 1)
            if i < len(board) - 1:
                dfs(i + 1, j, c_idx + 1)
            if j > 0:
                dfs(i, j - 1, c_idx + 1)
            if len(passed) == len(word):
                self.result = True

            passed.remove((i, j))
                

        for i in range(len(board)):
            for j in range(len(board[i])):
                dfs(i, j, 0)
        
        return self.result

    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        path = set()

        def dfs(r, c, i) -> bool:
            if i == len(word): return True

            if (r < 0 or c < 0 or 
                r >= ROWS or c >= COLS or
                board[r][c] != word[i] or
                (r, c) in path
            ):
                return False

            path.add((r, c))

            result = (dfs(r - 1, c, i + 1) or 
                dfs(r + 1, c, i + 1) or 
                dfs(r, c - 1, i + 1) or
                dfs(r, c + 1, i + 1))

            path.remove((r, c))

            return result

        for i in range(ROWS):
            for j in range(COLS):
                if (dfs(i, j, 0)): return True

        return False

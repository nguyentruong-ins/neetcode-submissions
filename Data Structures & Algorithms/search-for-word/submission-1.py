class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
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
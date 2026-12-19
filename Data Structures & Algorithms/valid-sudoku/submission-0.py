class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
            Do 3 checks for the board:
                - The first one will be checking all the rows 
                - The second one will be checking all the columns
                - The third one will be checking for the boxes

            We will use hash set for checking this
        """
        exists = set()
        l = len(board)
        w = len(board[0])

        # The first check
        for i in range(l):
            for j in range(w):
                ele = board[i][j]
                if (ele == "."):
                    continue
                if (ele in exists):
                    return False
                exists.add(ele)
            exists = set()

        # The second check
        for j in range(w):
            for i in range(l):
                ele = board[i][j]
                if (ele == "."):
                    continue
                if (ele in exists):
                    return False
                exists.add(ele)
            exists = set()
        
        # The third check
        for i in range(3):
            for j in range(3):
                for n in range(3):
                    for m in range(3):
                        ele = board[n + i*3][m + j*3]
                        if (ele == "."):
                            continue
                        if (ele in exists):
                            return False
                        exists.add(ele)
                exists = set()

        return True
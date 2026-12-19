class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
            Do 3 checks for the board:
                - The first one will be checking all the rows 
                - The second one will be checking all the columns
                - The third one will be checking for the boxes

            We will use hash set for checking this
        """
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for i in range(9):
            for j in range(9):
                ele = board[i][j]
                if (ele == "."):
                    continue
                
                if (
                    ele in rows[i] or
                    ele in cols[j] or
                    ele in squares[(i//3, j//3)]
                ):
                    return False
                
                rows[i].add(ele)
                cols[j].add(ele)
                squares[(i//3, j//3)].add(ele)
        
        return True
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [[] for i in range(9)]
        cols = [[] for i in range(9)]
        grid = [[[] for i in range (3)] for i in range(3)]

        for i in range(9):
            for j in range(9):
                if board[i][j].isdigit():
                    if (board[i][j] in rows[i]) or (board[i][j] in cols[j]) or (board[i][j] in grid[i//3][j//3]):
                        return False
                    else:
                        rows[i].append(board[i][j])
                        cols[j].append(board[i][j])
                        grid[i//3][j//3].append(board[i][j])
                        
        return True        
        
        
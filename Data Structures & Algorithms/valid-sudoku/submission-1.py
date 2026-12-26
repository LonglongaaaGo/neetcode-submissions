class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if not board: return False

        m, n = len(board),len(board[0])
        bs = m*n // 9
        row = [ set() for i in range(m)]
        col = [ set() for i in range(n)]
        block = [ set() for i in range(bs)]

        for i in range(m):
            for j in range(n):
                if board[i][j] == ".": continue
                idx = i//3 * 3 + j//3   
                if board[i][j] in row[i]:
                    return False
                if board[i][j] in col[j]:
                    return False
                if board[i][j] in block[idx]:
                    return False

                row[i].add(board[i][j])
                col[j].add(board[i][j])
                block[idx].add(board[i][j])

        return True
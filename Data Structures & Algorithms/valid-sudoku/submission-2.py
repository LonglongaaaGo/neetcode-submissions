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
                val = board[i][j]
                if val == ".": continue
                idx = i//3 * 3 + j//3   
                if val in row[i] or val in col[j] or val in block[idx]:
                    return False

                row[i].add(val)
                col[j].add(val)
                block[idx].add(val)

        return True
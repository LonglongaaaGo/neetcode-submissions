class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]: return
        h = len(board)
        w = len(board[0])
        mark = [[False] * w for i in range(h)]

        def dfs(board,r,c,map_):
            if not ((0<=r<h) and (0<=c<w)): return
            if map_[r][c] == True: return
            if board[r][c]=="X": return

            map_[r][c] = True
            steps = [(-1,0),(1,0),(0,-1),(0,1)]
            for step in steps:
                nr,nc = r+step[0], c+step[1]
                dfs(board,nr,nc,map_)
        
        for i in range(h):
            dfs(board,i,0,mark)
            dfs(board,i,w-1,mark)

        for i in range(w):
            dfs(board,0,i,mark)
            dfs(board,h-1,i,mark)

        for i in range(h):
            for j in range(w):
                if mark[i][j]: continue
                board[i][j] = "X"
        return
        


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        self.ans = False
        self.tag = [[0]*len(board[0]) for i in range(len(board))]
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                str_ = ""
                self.backtracking(board,word,i,j,str_)

        return self.ans

    
    def backtracking(self,board,word,x,y,str_):
        if self.ans == True: return
        if str_ == word:
            self.ans = True
            return

        steps = [(0,0),(-1,0),(0,-1),(1,0),(0,1)]
        for step in steps:
            x_f,y_f = step
            n_x,n_y = x+x_f,y+y_f
            if n_x>=0 and n_x< len(board) and n_y>=0 and  n_y< len(board[0]):
                if self.tag[n_x][n_y] != 0: continue
                char =board[n_x][n_y]
                len_ = len(str_)
                if char != word[len_]: continue
                str_+=char
                self.tag[n_x][n_y] = 1
                self.backtracking(board,word,n_x,n_y,str_)
                str_ = str_[:-1]
                self.tag[n_x][n_y] = 0



    
    






        
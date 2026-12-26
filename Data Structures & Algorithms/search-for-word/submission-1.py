class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if not board or not board[0]: return False

        self.ans = False
        self.tag = [[0]*len(board[0]) for i in range(len(board))]
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                if word[0] == board[i][j]:
                    self.backtracking(board,word,i,j,0)
                    if self.ans == True: return True

        return self.ans

    
    def backtracking(self,board,word,x,y,index):
        if self.ans == True: return
        #
        if not (x>=0 and x< len(board) and y>=0 and y< len(board[0])): return
        if self.tag[x][y] != 0: return
        if word[index] != board[x][y]: return

        if index+1 == len(word):
            self.ans = True
            return

        self.tag[x][y] = 1

        index+=1
        steps = [(-1,0),(0,-1),(1,0),(0,1)]
        for step in steps:
            x_f,y_f = step
            n_x,n_y = x+x_f,y+y_f
            self.backtracking(board,word,n_x,n_y,index)

        index-=1       
        self.tag[x][y] = 0



    
    






        
from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        
        count = 0
        def dfs(grid,x,y):
            if grid[x][y] == "0": return 

            elif grid[x][y] == "1": 
                grid[x][y] ="0"
            
            steps = [(0,1),(1,0),(-1,0),(0,-1)] 
            for step in steps:
                
                x_,y_ = step
                f_x,f_y = x+x_,y+y_
                if f_x<0 or f_x>=len(grid) or f_y<0 or f_y>=len(grid[0]): continue
                dfs(grid,f_x,f_y)

        def bfs(grid,a,b):
                
            que = deque()
            que.append((a,b))

            while que:
                
                for i in range(len(que)):
                    
                    x,y = que.popleft()
                    if grid[x][y] == "0": continue
                    if grid[x][y] == "1": grid[x][y] ="0"

                    steps = [(0,1),(1,0),(-1,0),(0,-1)] 
                    for step_ in steps:
                        x_,y_ = step_
                        f_x,f_y = x+x_,y+y_
                        if f_x<0 or f_x>=len(grid) or f_y<0 or f_y>=len(grid[0]): continue
                        if grid[f_x][f_y] == "1": 
                            que.append((f_x,f_y))
                    

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1": 
                    count+=1
                    # dfs(grid,i,j)
                    bfs(grid,i,j)

        return count


            



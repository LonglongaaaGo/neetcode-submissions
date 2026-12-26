from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]: return 0

        # def dfs(grid,x,y):
        #     if x<0 or x>=len(grid) or y<0 or y>=len(grid[0]): return

        #     if grid[x][y] == 1: self.count+=1
        #     grid[x][y] = 0
            
        #     steps = [(1,0),(0,1),(-1,0),(0,-1)]

        #     for step in steps:
        #         x_,y_ = step
        #         f_x,f_y = x+x_,y+y_

        #         if f_x<0 or f_x>=len(grid) or f_y<0 or f_y>=len(grid[0]): continue
        #         if grid[f_x][f_y] == 1:
        #             dfs(grid,f_x,f_y)

        def dfs(x, y):
            # 1. 边界检查，以及水域/已访问检查
            if x < 0 or x >= len(grid) or y < 0 or y >= len(grid[0]) or grid[x][y] == 0: 
                return 0
            
            # 2. 此时 grid[x][y] 必然是 1，先把它沉没（变成 0）
            grid[x][y] = 0

            # 3. 基础面积为 1，加上四个方向的递归结果
            return 1 + dfs(x+1, y) + dfs(x-1, y) + dfs(x, y+1) + dfs(x, y-1)


        def bfs(x,y):
            que = deque()

            count = 0
            if grid[x][y] == 1:
                count+=1

            grid[x][y] = 0
            que.append((x,y))
            
            while que:
                a,b = que.popleft()
                
                steps = [(1,0),(0,1),(-1,0),(0,-1)]
                for step in steps:
                    f_x,f_y = step[0]+a,step[1]+b
                    if f_x<0 or f_x>=len(grid) or f_y<0 or f_y>=len(grid[0]): continue
                    if grid[f_x][f_y] == 1:
                        count+=1
                        grid[f_x][f_y] = 0
                        que.append((f_x,f_y))
                    
            return count




        max_count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                self.count = 0
                if grid[i][j] == 1:
                    # self.count = dfs(i,j)
                    self.count = bfs(i,j)
                    if self.count>max_count:
                        max_count = self.count
            
        return max_count


                





        


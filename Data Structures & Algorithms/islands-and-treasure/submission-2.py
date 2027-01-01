
from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647

        def search(starts):

            que = deque()
            map_ = [[0]*n for i in range(m)]

            for x,y in starts:
                que.append((x,y,0))
                map_[x][y] = 1

            while len(que):
                
                (a,b,dis) = que.popleft()
                directions = [(-1,0),(0,-1),(1,0),(0,1)]
                for a_,b_ in directions:
                    n_a,n_b = a+a_,b+b_

                    if n_a>=0 and n_a<m and n_b>=0 and n_b<n:
                        if map_[n_a][n_b] == 1: continue
                        if grid[n_a][n_b]  == -1: continue
                        if grid[n_a][n_b]  == 0: continue

                        if dis+1 < grid[n_a][n_b]:
                            grid[n_a][n_b] = dis+1
                        que.append((n_a,n_b,dis+1))
                        map_[n_a][n_b] = 1



        m,n = len(grid),len(grid[0])
        starts = []
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    starts.append((i,j))


        search(starts)





class Solution:
    def uniquePaths(self, m: int, n: int) -> int:


        note = [ [-1]*n for i in range(m) ]
        
        def dfs(x,y):
            
            if x >= m-1 and y >= n-1:
                return 1
            
            if note[x][y] != -1: return note[x][y]

            if x == m-1: 
                note[x][y] = dfs(x, y+1)
                return note[x][y]
            if y == n-1:
                note[x][y] = dfs(x+1,y)
                return note[x][y]
            
            note[x][y] = dfs(x+1,y) + dfs(x, y+1)

            return note[x][y]


        ans = dfs(0,0)

        return ans
        
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]: return []
        h = len(heights)
        w = len(heights[0])

        a2p = [[False]* w for i in range(h)]
        p2a = [[False]* w for i in range(h)]
        
        def dfs(r,c,map_):
            map_[r][c] = True

            steps = [(-1,0),(1,0),(0,1),(0,-1)]

            for step in steps:
                nr,nc= r+step[0],c+step[1]
                if not((0<=nr<h) and (0<=nc<w)): continue
                if not map_[nr][nc] and heights[nr][nc]>=heights[r][c]:
                    dfs(nr,nc,map_)
        
        for i in range(w):
            dfs(0,i,p2a)
            dfs(h-1,i,a2p)
        
        for i in range(h):
            dfs(i,0,p2a)
            dfs(i,w-1,a2p)
        
        out_list = []
        for i in range(h):
            for j in range(w):
                if a2p[i][j] and p2a[i][j]:
                    out_list.append([i,j])

        return out_list
        
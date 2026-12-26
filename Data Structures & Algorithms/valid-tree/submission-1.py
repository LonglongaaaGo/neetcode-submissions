class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != n-1: return False        

        map_ = [[] for i in range(n)]
        
        for edge in edges:
            a,b = edge[0],edge[1]
            map_[a].append(b)
            map_[b].append(a)

        visit = [0]*(n+1)
                
        def dfs(map_,idx,parent):
            
            if visit[idx] == 1: return False
            if visit[idx] == 2: return True

            visit[idx] = 1
            
            nodes = map_[idx]
            for node in nodes:
                if parent == node: continue
                if not dfs(map_,node,idx): return False

            visit[idx] = 2

            return True
        
        for i in range(n):
            if visit[i] == 2: continue
            ans = dfs(map_,i,-1)
            if not ans: return False

        return ans

        


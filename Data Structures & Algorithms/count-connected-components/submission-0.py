class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        map_ = [[] for i in range(n)]
        for edge in edges:
            a,b = edge[0], edge[1]
            map_[a].append(b)
            map_[b].append(a)

    
        def dfs(idx,map_,visit):
            if idx in visit: return

            visit.add(idx)
            nodes = map_[idx]
            for node in nodes:
            
                dfs(node,map_,visit)
        
        graph = 0
        visit = set()
        for i in range(n):
            if i not in visit:
                graph+=1
                dfs(i,map_,visit)
        
        return graph




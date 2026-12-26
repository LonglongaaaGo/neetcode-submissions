class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        graph = [[] for i in range(n)]
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)

    
        def dfs(idx):
            if idx in visit: return

            visit.add(idx)
            nodes = graph[idx]
            for node in nodes:
                dfs(node)
        
        count = 0
        visit = set()
        for i in range(n):
            if i not in visit:
                count+=1
                dfs(i)
        
        return count




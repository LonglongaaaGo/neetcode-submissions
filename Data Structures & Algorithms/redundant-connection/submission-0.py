class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = {}
        for a,b in edges:
            if a not in graph: graph[a] = [b]
            else: graph[a].append(b)
            if b not in graph: graph[b] = [a]
            else: graph[b].append(a)
            
        visit = {node:0  for node in graph}
        min_ = float('inf')
        for node in graph: 
            if node < min_: min_ = node
        
        parent_map = {}
        start_node = None
        def dfs(node,parent):
            nonlocal start_node
            if node in visit and visit[node] == 1: 
                parent_map[node] = parent
                start_node = node
                return False
            if node in visit and visit[node] == 2: 
                return True

            parent_map[node] = parent
            visit[node] = 1
            
            nodes = graph[node]
            for node_ in nodes:
                if node_ == parent: continue
                if not dfs(node_,node): return False

            visit[node] = 2
            return True

        dfs(min_,-1)

        node_set = set()
        if start_node!=None:
            curr = start_node
            node_set.add(curr)
            while True:
                parent = parent_map[curr]
                curr = parent
                if curr == start_node: break
                node_set.add(curr)
        
        for a,b in reversed(edges):
            if a in node_set and b in node_set:
                return [a,b]
        return []
        
        





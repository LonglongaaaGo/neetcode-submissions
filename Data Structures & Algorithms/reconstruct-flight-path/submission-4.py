from typing import List
from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        
        graph = defaultdict(list)

        for a,b in tickets:
            graph[a].append(b)
        
        for a in graph:
            graph[a].sort(reverse=True)

        out_list = []
        def dfs(curr):
            
            nexts = graph[curr]
            while nexts:
                dfs(nexts.pop())
            out_list.append(curr)
        
        dfs("JFK")
        
        return out_list[::-1]




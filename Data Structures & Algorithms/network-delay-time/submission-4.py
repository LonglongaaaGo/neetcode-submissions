
import heapq
from collections import defaultdict
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        map_ = [[float('inf')]*(n+1) for i in range(n+1) ]

        graph = defaultdict(list)
        for ui,vi,ti in times:
            graph[ui].append((vi,ti))

        gap = {node:float('inf') for node in range(1,n+1,1) }
        gap[k] = 0
        heap = [(0,k)]
        while heap:
            cost,node = heapq.heappop(heap)
            if cost > gap[node]: continue
            nodes = graph[node]
            for vi,cost_ in nodes:
                if cost_ == float('inf'): continue
                if cost+cost_< gap[vi]:
                    gap[vi] = cost+cost_
                    heapq.heappush(heap,(gap[vi],vi))

        max_ = max(gap.values())
        
        return -1 if max_ == float('inf') else max_
        
        








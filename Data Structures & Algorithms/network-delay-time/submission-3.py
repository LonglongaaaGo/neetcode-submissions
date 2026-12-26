
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        map_ = [[float('inf')]*(n+1) for i in range(n+1) ]

        for ui,vi,ti in times:
            map_[ui][vi] = ti

        gap = {node:float('inf') for node in range(1,n+1,1) }
        gap[k] = 0
        heap = [(0,k)]
        while heap:
            cost,node = heapq.heappop(heap)
            if cost > gap[node]: continue
            lines = map_[node]
            for i in range(1,len(lines)):
                cost_ = lines[i]
                if cost_ == float('inf'): continue
                if cost+cost_< gap[i]:
                    gap[i] = cost+cost_
                    heapq.heappush(heap,(gap[i],i))

        max_ = -1
        for item in gap:
            if gap[item] == float('inf'): return -1
            if max_ < gap[item]: max_ = gap[item]
        return max_
        
        








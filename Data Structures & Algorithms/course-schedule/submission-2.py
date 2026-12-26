

from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        map_ = [[] for i in range(numCourses)]

        indegree = [0]*numCourses
        
        for pair in prerequisites:
            a,b = pair[0],pair[1]
            map_[b].append(a)
            indegree[a]+=1
        
        que = deque()
        for i in range(len(indegree)):
            if indegree[i] == 0:
                que.append(i)

        count = 0
        while que:
            node = que.popleft()
            count+=1

            for next_ in map_[node]:
                indegree[next_]-=1
                if indegree[next_] == 0:
                    que.append(next_)

        return count == numCourses


        # def dfs(idx,map_):
        #     if visit[idx]== 1:return False
        #     if visit[idx]== 2:return True

        #     visit[idx]= 1
        #     for next_ in map_[idx]:
        #         if not dfs(next_,map_): return False
        #     visit[idx] = 2
        #     return True

        # def bfs(idx,map_):
        #     que = deque()
        #     que.append(idx)

        #     while que:
        #         node = que.popleft()
        #         if visit[node] == 1: return False
        #         visit[node] = 1
        #         for n_node in map_[node]:
                    
        #             que.append(n_node)


        # for i in range(numCourses):
        #     if visit[i] == 0:
        #         # if not dfs(i,map_): return False
        #         if not bfs(i,map_): return False

        # return True
    
        










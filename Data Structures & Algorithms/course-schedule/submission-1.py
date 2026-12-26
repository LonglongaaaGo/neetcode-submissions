
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        map_ = [[] for i in range(numCourses)]

        for pair in prerequisites:
            a,b = pair[0],pair[1]
            map_[b].append(a)
        
        visit = [0]*numCourses
        def dfs(idx,map_):
            if visit[idx]== 1:return False
            if visit[idx]== 2:return True

            visit[idx]= 1
            for next_ in map_[idx]:
                if not dfs(next_,map_): return False
            visit[idx] = 2
            return True

        # def bfs(idx,map_)



        for i in range(numCourses):
            if visit[i] == 0:
                if not dfs(i,map_): return False

        return True
    
        










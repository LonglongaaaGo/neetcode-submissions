import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        dis = []
        for point in points:
            x = point[0]
            y = point[1]
            dis_ = (x*x+y*y)
            dis.append([dis_,point])
        
        dis.sort()
        out_ = []
        for i in range(k):
            out_.append(dis[i][1])
        return out_



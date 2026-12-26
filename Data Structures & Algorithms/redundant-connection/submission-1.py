class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        max_ = -1
        for a,b in (edges):
            if a> max_: max_ = a
            if b> max_: max_ = b
        
        parents = [x for x in range(max_+1)]
        
        def find(x):
            if x!= parents[x]:
                parents[x] = find(parents[x])
            return parents[x]
        
        for a,b in (edges):
            u_ = find(a)
            v_ = find(b)

            if u_ == v_:
                return [a,b]
            
            parents[u_] = v_
        





        
        





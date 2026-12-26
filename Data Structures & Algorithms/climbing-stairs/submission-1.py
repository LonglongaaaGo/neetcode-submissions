class Solution:
    def climbStairs(self, n: int) -> int:
        
        note = [-1] * (n+1)

        def dfs(step):
            if step <=0: return 0
            if step == 1: return 1
            if step == 2: return 2

            if note[step] != -1:
                return note[step]

            note[step] = dfs(step-1) + dfs(step-2)
        
            return note[step]

        return dfs(n)

        
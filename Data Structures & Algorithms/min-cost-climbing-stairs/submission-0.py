class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if not cost: return 0

        memo = [-1]*len(cost)

        def dfs(idx):
            if idx >= len(cost): return 0
            if memo[idx]!=-1:
                return memo[idx]
            
            count = min(dfs(idx + 1), dfs(idx + 2)) + cost[idx]
            memo[idx] = count
            return count
        

        return min(dfs(0),dfs(1))
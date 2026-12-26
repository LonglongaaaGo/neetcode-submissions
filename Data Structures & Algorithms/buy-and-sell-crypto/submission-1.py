class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n<=1: return 0

        max_prof = 0
        min_left = prices[0]
        for i in range(1,n):
            max_prof = max(max_prof, prices[i]-min_left)
            
            min_left = min(min_left,prices[i])            
        
        
        return max_prof


        

        
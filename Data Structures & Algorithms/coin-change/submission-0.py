class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        
        note = [-2]*(amount+1)

        def dp(coins,amount):
            if amount < 0:
                return -1;
            if amount == 0:
                return 0;
            if note[amount]!= -2:
                return note[amount]

            min_ = float('inf');
            for coin in (coins):    
                times = dp(coins,amount-coin)
                if times == -1: continue
                min_ = min(min_,times)

            if min_ == float('inf'): 
                note[amount] = -1
                return note[amount]
            note[amount] = min_+1 
            return note[amount]
        
        ans = dp(coins,amount)

        return ans
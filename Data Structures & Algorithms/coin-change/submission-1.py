class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = [None]*(amount+1)

        def dp(coins,amount):
            if amount < 0: return float('inf');
            if amount == 0: return 0;
            if memo[amount]!= None: return memo[amount]

            min_ = float('inf');
            for coin in (coins):    
                times = dp(coins,amount-coin)
                if times + 1 < min_:
                    min_ = times + 1
            memo[amount] = min_
            return memo[amount]
        
        ans = dp(coins,amount)

        return ans if ans != float('inf') else -1
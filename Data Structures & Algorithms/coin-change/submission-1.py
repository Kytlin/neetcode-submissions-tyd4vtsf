class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n, c = amount + 1, len(coins)
        
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for cur_amount in range(1, n):
            for i in range(c):
                if cur_amount - coins[i] >= 0:
                    dp[cur_amount] = min(dp[cur_amount], 1 + dp[cur_amount - coins[i]])
        
        return dp[-1] if dp[-1] < amount + 1 else -1
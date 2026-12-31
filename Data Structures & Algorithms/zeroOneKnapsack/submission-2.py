class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:

        if len(profit) == 1:
            return profit[0] if weight[0] <= capacity else 0 
        
        n, m = len(profit), capacity + 1
        dp = [0] * m

        for i in range(weight[0], m):
            dp[i] = profit[0]

        for row in range(1, n):
            cur = [0] * m

            for col in range(1, m):
                skip = dp[col]
                include = 0

                if col - weight[row] >= 0:
                    include = dp[col-weight[row]] + profit[row]

                cur[col] = max(skip, include)

            dp = cur
                
        return dp[-1]
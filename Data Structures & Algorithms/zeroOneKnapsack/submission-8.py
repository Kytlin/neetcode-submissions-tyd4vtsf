class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        n = len(profit)
        dp = [0] * (capacity + 1) 

        for cur_cap in range(weight[0], capacity + 1):
            dp[cur_cap] = profit[0]

        for i in range(1, n):
            prev_dp = dp[:]
            for cur_cap in range(capacity + 1):
                skip = prev_dp[cur_cap]
                include = 0
                if cur_cap - weight[i] >= 0:
                    include = prev_dp[cur_cap - weight[i]] + profit[i]
                dp[cur_cap] = max(skip, include)

        return dp[-1]
class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        n = len(profit)
        cache = {}

        def dfs(i, rem_cap):
            if i == n:
                return 0

            if (i, rem_cap) in cache:
                return cache[(i, rem_cap)]

            res = dfs(i+1, rem_cap)
            if rem_cap - weight[i] >= 0:
                res = max(res, profit[i] + dfs(i+1, rem_cap - weight[i]))

            cache[(i, rem_cap)] = res
            return res

        return dfs(0, capacity)
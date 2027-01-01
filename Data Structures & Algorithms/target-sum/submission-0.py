class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}

        def dfs(i, cur_sum):
            if i == len(nums):
                return 1 if cur_sum == target else 0

            if (i, cur_sum) in cache:
                return cache[(i, cur_sum)]

            add = dfs(i+1, cur_sum + nums[i])
            sub = dfs(i+1, cur_sum - nums[i])

            cache[(i, cur_sum)] = add + sub
            return cache[(i, cur_sum)]

        return dfs(0, 0)
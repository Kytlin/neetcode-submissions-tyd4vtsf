class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        
        def dfs(i):
            if i == 0:
                return 0

            if i == 1:
                return nums[0]

            if i in memo:
                return memo[i]

            take = dfs(i-2) + nums[i-1]
            skip = dfs(i-1)

            memo[i] = max(take, skip)
            return memo[i]

        return dfs(len(nums))
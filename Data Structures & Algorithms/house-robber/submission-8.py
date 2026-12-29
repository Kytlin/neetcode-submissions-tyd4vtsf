class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = [0] * (len(nums) + 1)
        memo[1] = nums[0]

        for i in range(2, len(nums)+1):
            take, skip = memo[i-2] + nums[i-1], memo[i-1]
            memo[i] = max(take, skip)

        return memo[-1]
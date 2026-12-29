class Solution:
    def rob(self, nums: List[int]) -> int:
        prev, cur = 0, nums[0]

        for i in range(2, len(nums)+1):
            take, skip = prev + nums[i-1], cur
            prev, cur = cur, max(take, skip)

        return cur
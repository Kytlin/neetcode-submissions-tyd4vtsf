class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 == 1:
            return False

        n, half_sum = len(nums), sum(nums) // 2
        cache = {}

        def dfs(i, cur_sum):
            if cur_sum > half_sum:
                return False
                
            if i == len(nums):
                return cur_sum == half_sum

            if (i, cur_sum) in cache:
                return cache[(i, cur_sum)]

            skip = dfs(i+1, cur_sum)
            include = dfs(i+1, cur_sum + nums[i])

            cache[(i, cur_sum)] = skip or include
            return cache[(i, cur_sum)]
        
        return dfs(0, 0)

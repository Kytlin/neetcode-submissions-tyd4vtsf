class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        idx_count_map = { 0: 1 }

        res, cur_sum = 0, 0
        for i, num in enumerate(nums):
            cur_sum += num
            if cur_sum - k in idx_count_map:
                res += idx_count_map[cur_sum - k]
            
            if cur_sum not in idx_count_map:
                idx_count_map[cur_sum] = 1
            else:
                idx_count_map[cur_sum] += 1

        return res
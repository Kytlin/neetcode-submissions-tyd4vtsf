from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        pre_sum_dict = defaultdict(int)
        pre_sum_dict[0] = 1

        res, pre_sum = 0, 0
        for num in nums:
            pre_sum += num
            if pre_sum - k in pre_sum_dict:
                res += pre_sum_dict[pre_sum - k]
            pre_sum_dict[pre_sum] += 1

        return res
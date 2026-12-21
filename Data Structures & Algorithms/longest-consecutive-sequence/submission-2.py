class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        distinct_nums = set(nums)

        while distinct_nums:
            num = distinct_nums.pop()
            offset, seq_len = 1, 1
            while num + offset in distinct_nums:
                distinct_nums.remove(num + offset)
                seq_len += 1
                offset += 1

            offset = 1
            while num - offset in distinct_nums:
                distinct_nums.remove(num - offset)
                seq_len += 1
                offset += 1
            
            res = max(res, seq_len)

        return res
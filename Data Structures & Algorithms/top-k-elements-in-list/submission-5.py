from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_count = Counter(nums)
        max_freq = max(freq_count.values())
        buckets = [[] for _ in range(max_freq + 1)]

        for num, count in freq_count.items():
            buckets[count].append(num)

        res = []
        for count in range(max_freq, 0, -1):
            res.extend(buckets[count])
            if len(res) == k:
                return res